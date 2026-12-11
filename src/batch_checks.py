"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = SIZES[box["label"]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

# ---- BTSD T3: audit plan thresholds and evidence (no automatic fixes). ----
BTSD_MIN_N = 10
BTSD_MIN_FRAMES = 3
BTSD_MIN_SHARE = 0.60
BTSD_SIZE_SHIFT = 0.15
BTSD_RATE_SHIFT = 0.20


def _median(v):
    return float(statistics.median(v)) if len(v) else None


def _mad(v):
    m = _median(v)
    return _median([abs(x-m) for x in v]) if m is not None else None


def _enough(rows):
    return len(rows) >= BTSD_MIN_N and len({b['frame'] for b, _ in rows}) >= BTSD_MIN_FRAMES


def _ground(b, ctx):
    g = ctx.ground_z(b)
    return None if g is None or not math.isfinite(g) else g


def _xy(b, ctx):
    # Visible returns are a proxy, not the actual object center. Exclude ground and occluded boxes.
    if b.get('occluded', False):
        return None
    g = _ground(b, ctx)
    if g is None:
        return None
    pts = ctx.points_in(b)
    pts = pts[np.isfinite(pts[:, :3]).all(axis=1) & (pts[:, 2] > g + 0.2)]
    if len(pts) < 20:
        return None
    return [float(x) for x in np.median(pts[:, :2], axis=0) - [b['x'], b['y']]]


def _yaw(b, ctx):
    if b['label'] != 'Cyclist':
        return None
    cars = [a for a in ctx.neighbors(b, 8) if a['label'] == 'Car']
    if not cars:
        return None
    a = min(cars, key=lambda a: math.hypot(a['x']-b['x'], a['y']-b['y']))
    return abs(math.degrees((b['yaw']-a['yaw']+math.pi) % math.tau-math.pi))


def _outside(b):
    return any(not lo <= b[k] <= hi for k, (lo, hi) in zip('lwh', SIZES[b['label']]))


def rule_center_proxy(box, ctx):
    d = _xy(box, ctx)
    return ['E7'] if d is not None and math.hypot(*d) > .3 else []


def rule_yaw_proxy(box, ctx):
    d = _yaw(box, ctx)
    return ['E1'] if d is not None and d > 135 else []


def _samples(rows, score):
    # Candidates only, not a claim of errors or a count of opened boxes.
    ranked = sorted(rows, key=lambda r: (-score(r[1]), r[0]['frame'], r[0]['box_id']))
    selected, seen = [], set()
    for b, v in ranked:
        if b['frame'] not in seen:
            selected.append((b, v)); seen.add(b['frame'])
        if len(selected) == 3:
            break
    if len(selected) < 3:
        used = {(b['frame'], b['box_id']) for b, _ in selected}
        selected.extend((b,v) for b,v in ranked if (b['frame'], b['box_id']) not in used)
    return [{'frame':b['frame'], 'box_id':b['box_id'], 'value':v} for b,v in selected[:3]]


def _groups(boxes):
    return {c:[b for b in boxes if b['label']==c] for c in SIZES}


def _stats(boxes, ctx):
    out = {}
    for c, group in _groups(boxes).items():
        if not group:
            continue
        z, xy, yaw = [], [], []
        for b in group:
            g = _ground(b, ctx)
            if g is not None: z.append((b, base(b)-g))
            d = _xy(b, ctx)
            if d is not None: xy.append((b,d))
            a = _yaw(b,ctx)
            if a is not None: yaw.append((b,a))
        sizes = [(b,[b[k] for k in 'lwh']) for b in group]
        med_z = _median([v for _,v in z])
        med_xy = [_median([v[i] for _,v in xy]) for i in range(2)] if xy else None
        norm_xy = math.hypot(*med_xy) if med_xy is not None else None
        same_z = (sum(v*math.copysign(1,med_z) > .3 for _,v in z)/len(z)) if z else None
        same_xy = (sum((v[0]*med_xy[0]+v[1]*med_xy[1])/(math.hypot(*v)*norm_xy) >= math.sqrt(.5)
                       for _,v in xy if math.hypot(*v) > .3)/len(xy)) if norm_xy and xy else (0.0 if xy else None)
        bases = [base(b) for b in group]
        out[c] = {'n':len(group), 'frames':len({b['frame'] for b in group}),
            'median_base':_median(bases), 'mad_base':_mad(bases), 'ref_base':REF_BASE[c],
            'ground_n':len(z), 'ground_frames':len({b['frame'] for b,_ in z}), 'ground_eligible':_enough(z),
            'ground_median':med_z, 'ground_mad':_mad([v for _,v in z]), 'ground_same_share':same_z,
            'ground_candidates':_samples(z,lambda v:v*math.copysign(1,med_z)),
            'size_eligible':_enough(sizes), 'size_median':[_median([b[k] for b in group]) for k in 'lwh'],
            'size_mad':[_mad([b[k] for b in group]) for k in 'lwh'], 'outside_rate':sum(_outside(b) for b in group)/len(group),
            'size_candidates':_samples(sizes,lambda v:sum(max(lo-x, x-hi,0)/max(lo,1e-9) for x,(lo,hi) in zip(v,SIZES[c]))),
            'xy_n':len(xy), 'xy_frames':len({b['frame'] for b,_ in xy}), 'xy_eligible':_enough(xy),
            'xy_median':med_xy, 'xy_norm':norm_xy, 'xy_mad':[_mad([v[i] for _,v in xy]) for i in range(2)] if xy else None,
            'xy_same_share':same_xy, 'xy_candidates':_samples(xy,lambda v:(v[0]*med_xy[0]+v[1]*med_xy[1])/norm_xy if norm_xy else math.hypot(*v)),
            'yaw_n':len(yaw), 'yaw_frames':len({b['frame'] for b,_ in yaw}), 'yaw_eligible':_enough(yaw),
            'yaw_reverse_rate':sum(v>135 for _,v in yaw)/len(yaw) if yaw else None,
            'yaw_candidates':_samples(yaw,lambda v:v)}
    return out


def _peers(ctx, cls, metric, eligible):
    return [stats[cls][metric] for name,stats in ctx.all_stats.items()
            if name != ctx.lot_name and cls in stats and stats[cls][eligible] and stats[cls][metric] is not None]


def _result(kind, evidence, triggered):
    evidence['triggered_classes'] = triggered
    return {'flag':bool(triggered), 'type':kind if triggered else 'L-NONE', 'evidence':evidence}


def batch_rule_base(lot, ctx):
    ev, hit = {}, []
    for c,s in ctx.stats.items():
        peer = _median(_peers(ctx,c,'ground_median','ground_eligible'))
        m = s['ground_median']
        candidate = s['ground_eligible'] and abs(m) > .3 and s['ground_same_share'] >= .6
        unique = bool(candidate and peer is not None and abs(m-peer) > .3)
        ev[c] = {k:s[k] for k in ('median_base','mad_base','ref_base','ground_n','ground_frames','ground_eligible','ground_median','ground_mad','ground_same_share','ground_candidates')}
        ev[c].update(peer_median=peer, absolute_reference_delta=s['median_base']-s['ref_base'], candidate=candidate, distinct_from_peers=unique, peer_missing=peer is None)
        if candidate: hit.append(c)
    return _result('L-Z',ev,hit)


def batch_rule_size(lot, ctx):
    ev, hit = {}, []
    for c,s in ctx.stats.items():
        pp = _peers(ctx,c,'size_median','size_eligible')
        med = [_median([v[i] for v in pp]) for i in range(3)] if pp else None
        rate = _median(_peers(ctx,c,'outside_rate','size_eligible'))
        delta = [s['size_median'][i]/med[i]-1 for i in range(3)] if med else None
        rate_delta = s['outside_rate']-rate if rate is not None else None
        candidate = bool(s['size_eligible'] and ((delta is not None and max(map(abs,delta)) > .15) or (rate_delta is not None and rate_delta > .20)))
        ev[c] = {k:s[k] for k in ('n','frames','size_eligible','size_median','size_mad','outside_rate','size_candidates')}
        ev[c].update(peer_median=med, peer_outside_rate=rate, relative_shift=delta, outside_rate_delta=rate_delta, candidate=candidate, peer_missing=not bool(pp))
        if candidate and delta is not None and max(map(abs,delta)) > .15:
            axis=max(range(3),key=lambda i:abs(delta[i]))
            ev[c]['size_candidates']=_samples([(b,[b[k] for k in 'lwh']) for b in lot if b['label']==c],lambda v:(v[axis]/med[axis]-1)*math.copysign(1,delta[axis]))
        if candidate: hit.append(c)
    return _result('L-SIZE',ev,hit)


def batch_rule_center(lot, ctx):
    ev, hit = {}, []
    for c,s in ctx.stats.items():
        pp = _peers(ctx,c,'xy_median','xy_eligible')
        peer = [_median([v[i] for v in pp]) for i in range(2)] if pp else None
        d = math.dist(s['xy_median'],peer) if peer is not None and s['xy_median'] is not None else None
        candidate = bool(s['xy_eligible'] and s['xy_norm'] > .3 and s['xy_same_share'] >= .6)
        ev[c] = {k:s[k] for k in ('xy_n','xy_frames','xy_eligible','xy_median','xy_norm','xy_mad','xy_same_share','xy_candidates')}
        ev[c].update(peer_median=peer, peer_delta=d, candidate=candidate, distinct_from_peers=bool(candidate and d is not None and d>.3), peer_missing=peer is None)
        if candidate: hit.append(c)
    return _result('L-XY',ev,hit)


def batch_rule_heading(lot, ctx):
    ev, hit = {}, []
    if 'Cyclist' in ctx.stats:
        c='Cyclist'; s=ctx.stats[c]
        peer=_median(_peers(ctx,c,'yaw_reverse_rate','yaw_eligible'))
        rate=s['yaw_reverse_rate']; delta=rate-peer if rate is not None and peer is not None else None
        candidate=bool(s['yaw_eligible'] and delta is not None and delta >= .20)
        ev[c]={k:s[k] for k in ('yaw_n','yaw_frames','yaw_eligible','yaw_reverse_rate','yaw_candidates')}
        ev[c].update(peer_rate=peer, rate_delta=delta, candidate=candidate, needs_camera_confirmation=True)
        if candidate: hit.append(c)
    return _result('L-YAW',ev,hit)


def _flag_rates(boxes, rows):
    tested={'E1','E2','E3','E6','E7'}
    out={}
    for c, group in _groups(boxes).items():
        if not group: continue
        out[c] = {code:len({(r[1],r[2]) for r in rows if r[3]==c and r[4]==code})/len(group)
                  if code in tested and (code!='E1' or c=='Cyclist') else None for code in (f'E{i}' for i in range(1,9))}
    return out



def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}", occluded=str(raw.get("occluded", False)).lower() in {"1", "true"}))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    contexts = {name: LotContext(lot_dir, read_lot(path)) for name, (lot_dir,path) in lots.items()}
    all_stats = {name: _stats([b for group in ctx.by_frame.values() for b in group],ctx) for name,ctx in contexts.items()}
    for name, ctx in contexts.items():
        boxes = [b for group in ctx.by_frame.values() for b in group]
        ctx.lot_name, ctx.stats, ctx.all_stats = name, all_stats[name], all_stats
        start_flags = len(flags)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries, metrics = [], {}
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            metrics[rule_name] = result.get("evidence", {})
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        # Keep all metric evidence, including unflagged and missing measurements.
        metrics["flag_rates_all_boxes"] = _flag_rates(boxes, flags[start_flags:])
        for entry in entries or [{"lot":name,"flag":False,"type":"L-NONE","evidence":{}}]:
            entry = dict(entry, evidence=dict(entry["evidence"]))
            entry["evidence"]["all_metrics"] = {k:v for k,v in metrics.items() if k != entry.get("rule")}
            report.append(entry)
        table.extend(class_table(name, boxes))
    rates = {e["lot"]:e["evidence"]["all_metrics"]["flag_rates_all_boxes"] for e in report}
    for entry in report:
        name = entry["lot"]
        peers = {}
        for cls, codes in rates[name].items():
            peers[cls] = {code:_median([rs[cls][code] for other,rs in rates.items() if other!=name and cls in rs and rs[cls][code] is not None and all_stats[other][cls]["size_eligible"]]) for code in codes}
        entry["evidence"]["all_metrics"]["flag_rates_peer_median"] = peers
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
