# Quyết định cho 6 batch · Nhóm BTSD

Seed QC: `random.seed("BTSD")`
Phương pháp: Automated QC, 60 mẫu.
Phân công: P1, P2, P3, P4 — 15 box/người.

| Batch | Quyết định | Lỗi hàng loạt | chinh | nang | Nguyên nhân gốc | Số liệu |
|---|---|---|---:|---:|---|---|
| lo1 | Rework | L-NONE | 8 | 0 | model | E2 3/9 |
| lo2 | Rework | L-SIZE | 6 | 0 | model | E7 3/10 |
| lo3 | Rework | L-NONE | 8 | 0 | model | E7 5/10 |
| lo4 | Rework | L-NONE | 10 | 0 | model | E3 4/10 |
| lo5 | Rework | L-NONE | 8 | 0 | model | E7 4/10 |
| lo6 | Rework | L-NONE | 9 | 0 | model | E2 4/11 |

## Luật quyết định

QC tự động trên 60 mẫu, seed BTSD.
Mỗi box có cờ được quy ước mức chinh.
Không tự suy diễn mức nang.
Không có cờ được ghi OK theo Auto QC.
Nếu nhiều cờ, chọn một mã theo thứ tự ưu tiên.
Giữ đầy đủ các cờ trong note.
Rework khi lỗi chính lặp trên 30% mẫu
hoặc còn cảnh báo batch rõ ràng.
Nguyên nhân model là giả thuyết kỹ thuật.
Reviewer là người được phân công phụ trách mẫu.
