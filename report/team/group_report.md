# BÁO CÁO NHÓM BTSD — DAY 25: BATCH AUDIT

**Lớp:** L2A · **Nhóm:** BTSD  
**Mốc dữ liệu:** `lock-d25` — `0460349`  
**Phương pháp QC cuối:** Automated QC trên tập mẫu 60 cuboid.

## 1. Mục tiêu và tổ chức thực hiện

Bài thực hành hướng đến phát hiện sai lệch cuboid mang tính hệ thống trong dữ liệu pre-label, thay vì sửa từng box một cách rời rạc. Nhóm xây dựng quy tắc kiểm tra cấp lô, phân bổ ngân sách mở box, thử nghiệm phép sửa hình học, đo lại chất lượng, lập phiếu lỗi cho đội model và đưa ra quyết định bàn giao cho sáu lô.

| MSSV (5 số cuối) | Thành viên | Mã vai | Phụ trách theo TEAM.md |
|---|---|---|---|
| 03082 | Hoàng Quang Quyền | P1 | Điều phối, script và thuật toán |
| 03172 | Hoàng Kim Chi | P2 | Guideline, audit plan |
| 03092 | Hồ Đăng Mạnh | P3 | Audit log, báo cáo lỗi model |
| 03085 | Phạm Gia Bách | P4 | QC, decision |

| Vòng | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| R1 — đọc báo cáo | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| R2 — mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| R3 — xác minh | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

Bảng trên là phân công của nhóm, không tự động chứng minh từng thành viên đã thực hiện tất cả lượt kiểm tra được giao.

## 2. T1 — Đo chi phí pre-label

Frame đối chiếu Day 24: `s02f09`. Model PointPillars Day 14, thời gian inference được ghi nhận là 2,0 giây. Kết quả ban đầu có 30 cuboid; bản sau sửa có 17 cuboid. Chi phí quy đổi: C = 0,3 × số xóa + 1 × số thêm + 0,5 × số sửa.

| So sánh | Giữ | Sửa | Xóa | Thêm | Chi phí |
|---|---:|---:|---:|---:|---:|
| Pre-label → bản sửa | 11 | 2 | 17 | 4 | 10,1 |
| Pre-label → tham chiếu Day 24 | 14 | 2 | 14 | 5 | 10,2 |
| Bản sửa → tham chiếu Day 24 | 11 | 6 | 0 | 4 | 7,0 |

So với vẽ mới 17 box, chi phí quy đổi giảm 40,6%. Đây là kết quả trên một frame, không phải thời gian lao động đo trực tiếp. Snapshot `r1_L2_T.csv` dùng đối chiếu Day 24 chưa được xác nhận là v1 cuối hoặc gold. Script phát 33 cờ trên 20/30 box; E7 có 15 cờ, E2 có 13 cờ. Ví dụ `s02f09:p2` có confidence 0,9357 nhưng vẫn có E7, cho thấy confidence cao không bảo đảm hình học đúng.

## 3. T2–T3 — Kế hoạch và phát hiện lỗi

Dữ liệu gồm 6 lô, 36 frame, 1.092 cuboid, trong đó 1.060 cuboid nằm trong phạm vi 50 m. Nhóm giới hạn 40 lượt mở box ở Audit, ưu tiên mẫu nghi vấn và mẫu đối chứng. T6 là tập QC riêng, không cộng vào ngân sách mở box T4.

Các phép đo cấp lô dùng median, MAD, tỷ lệ ngoài ngưỡng và so sánh theo class giữa các lô. Bốn nhóm kiểm tra là L-Z, L-SIZE, L-XY và L-YAW. Kết quả ban đầu: 1.483 cờ cấp box, 5 cảnh báo cấp lô trên 4 lô.

| Lô | Bất thường cấp lô ban đầu | Bằng chứng / hướng xử lý |
|---|---|---|
| lo1 | Không có | Giữ bản gốc; theo dõi lỗi cấp box |
| lo2 | L-SIZE | Cyclist thấp; cảnh báo Pedestrian có khả năng nhầm do 13/13 box nằm trong Bảng 4.3 |
| lo3 | Không có | Giữ bản gốc; theo dõi lỗi cấp box |
| lo4 | L-SIZE | 135/135 Car nằm ngoài Bảng 4.3 theo báo cáo script |
| lo5 | L-Z, L-SIZE | Pedestrian; mẫu nhỏ, cần thận trọng |
| lo6 | L-Z | Sai lệch Z bổ sung khoảng 0,439 m trên Car và Cyclist |

Không có cảnh báo L-XY hoặc L-YAW không chứng minh hai loại lỗi này không tồn tại. Cảnh báo cấp lô là ứng viên cần đánh giá, không phải ground truth.

## 4. T4 — Hiệu chỉnh V5 và đánh giá trước/sau

| Lô | Class | Box đổi | Phép sửa | Cờ trước → sau |
|---|---|---:|---|---:|
| lo2 | Cyclist | 10 | h × 1,188 có điều kiện; h < 1,4 m, phạm vi ≤ 50 m, giữ đáy | 27 → 23 |
| lo4 | Car | 135 | Scale L/W/H: 1,141 / 1,168 / 1,174; giữ đáy | 277 → 212 |
| lo5 | Pedestrian | 10 | Scale L × 0,733 và dz = −0,325 m | 15 → 9 |
| lo6 | Car | 118 | Adaptive dz, giới hạn −0,439 m; target 0,07913 m | 252 → 188 |
| lo6 | Cyclist | 52 | Adaptive dz, giới hạn −0,439 m; target 0,11612 m | 55 → 38 |
| **Tổng** | | **325** | | **626 → 470** |

| Lô | Tổng cờ V0 | Tổng cờ V5 | Giảm |
|---|---:|---:|---:|
| lo1 | 309 | 309 | 0 |
| lo2 | 125 | 121 | 4 |
| lo3 | 217 | 217 | 0 |
| lo4 | 304 | 239 | 65 |
| lo5 | 214 | 208 | 6 |
| lo6 | 314 | 233 | 81 |
| **Tổng** | **1.483** | **1.327** | **156** |

V5 giảm 10,52% tổng cờ và giảm 24,92% số cờ trên các class được sửa. Cảnh báo cấp lô giảm 5 → 1, còn L-SIZE ở lo2. Các số trên là số cờ, không phải số box sai; một box có thể mang nhiều cờ. Chưa có phép đo ground truth chứng minh mức tăng độ chính xác tương ứng.

### Ngân sách và tính toàn vẹn của Audit Log

`audit_log.csv` bản khóa có 36 dòng với `opened=Y`, nhưng 30 dòng được ghi rõ `SIMULATED - test only`. Chỉ 6 dòng P1 có ghi nhận Human review (4 ở lo6, 2 ở lo5); không tính 30 dòng mô phỏng là lượt mở thực tế hay kết quả kiểm tra của P2–P4. Vì vậy con số 36/40 chỉ là quy mô danh sách và kết quả thử nghiệm, còn 6/40 là số lượt có ghi nhận quan sát không mô phỏng trong hồ sơ. Cột `rechecked` của `fix_log.csv` chưa được điền. Mức xác minh thực tế chưa đủ để kết luận các phép sửa đều đúng.

## 5. T5 — Lỗi model và kiến nghị

Nhóm tạo bốn phiếu TK-01 đến TK-04 cho lo2, lo4, lo6 và lo5. Báo cáo phân tích 20 nhóm class × batch, chia ba dải khoảng cách <15 m, 15–30 m và 30–50 m; số cờ không ghép được với box là 0 ở cả hai phiên bản.

- Lo2: kiểm tra head hồi quy chiều cao Cyclist; L-SIZE chưa được giải quyết hoàn toàn.
- Lo4: hiệu chuẩn hồi quy kích thước Car, đối chiếu với đặc trưng point cloud theo khoảng cách.
- Lo6: rà ground estimation, hiệu chuẩn trục Z và độ ổn định của phép dịch.
- Lo5: kiểm tra kích thước và đáy Pedestrian, lưu ý mẫu nhỏ.

Nguyên nhân model hoặc cảm biến là giả thuyết dựa trên phân bố sai lệch, chưa đủ bằng chứng quy kết nguyên nhân duy nhất. Day 24 tập trung sửa nhãn trong chuỗi; Day 25 tập trung mẫu sai lệch hệ thống của pre-label. Chưa có đối chiếu định lượng đủ để kết luận lỗi người nhiều hơn hay ít hơn lỗi model.

## 6. T6 — QC tự động và quyết định bàn giao

Seed `random.seed("BTSD")`. Tập mẫu gồm 60 cuboid từ phiên bản cuối, tối thiểu 8 mẫu/lô, giữ ID và SHA-256. P1–P4 được phân công 15 mẫu/người; kết quả do thuật toán sinh. Quy ước ghi một mã ưu tiên cho box nhiều cờ, giữ toàn bộ mã trong note; mọi box có cờ được gán mức `chinh`, không có cờ ghi `OK` theo Auto QC, không tự gán mức `nang`.

| Lô | Mẫu | Có cờ | Không cờ | Mã chính lặp nhất | Phán quyết khóa |
|---|---:|---:|---:|---|---|
| lo1 | 9 | 8 | 1 | E2 3/9 | Rework |
| lo2 | 10 | 6 | 4 | E7 3/10 | Rework |
| lo3 | 10 | 8 | 2 | E7 5/10 | Rework |
| lo4 | 10 | 10 | 0 | E3 4/10 | Rework |
| lo5 | 10 | 8 | 2 | E7 4/10 | Rework |
| lo6 | 11 | 9 | 2 | E2 4/11 | Rework |
| **Tổng** | **60** | **49** | **11** | | |

Tỷ lệ có cờ là 81,67%; đây không phải tỷ lệ lỗi thật. Mức `nang` bằng 0 do quy ước tự động, không chứng minh không có lỗi nghiêm trọng. Giữ nguyên quyết định đã khóa. Lo2 được chọn Rework do L-SIZE còn tồn tại dù E7 chính lặp đúng 30%. Các lô khác được Rework theo quy tắc lặp trên 30%; cần phân biệt lỗi chung của model với lỗi đặc thù từng lô trước khi đổi phán quyết. `root_cause=model` trong diagnosis là giả thuyết làm việc.

## 7. T7–T8 — Đối chiếu và bài học

Chưa có đáp án coach hoặc biên bản phản biện trong tài liệu được dùng để tổng hợp. Không tự xác nhận false positive/false negative, không suy đoán gold và không thay đổi bản đã khóa. Điểm cần phản biện: sáu lô đều Rework theo quy ước mức `chinh`, nhưng chỉ lo2 còn cảnh báo cấp lô; cần đánh giá bằng chứng về lỗi chung của model. Một phép sửa làm giảm cờ tổng vẫn có thể sinh cờ mới ở từng box, nên cần theo dõi tác động phụ và có phương án rollback.

Bài học: tự động hóa giúp mở rộng QC, nhưng cần tách rõ dữ liệu quan sát, cảnh báo tự động, giả thuyết nguyên nhân và dữ liệu thử nghiệm. Checkpoint PASS xác nhận cấu trúc hồ sơ, không xác nhận độ đúng của nhãn.

## 8. Bằng chứng

Bản khóa: [0460349](https://github.com/quyenhoang0712/K5-L2A-DAY25-BTSD-Batch-Audit/tree/lock-d25).

- [TEAM](../../TEAM.md), [Prelabel report](../../ket-qua/prelabel_report.md), [Audit plan](../../ket-qua/audit_plan.md)
- [Script](../../src/batch_checks.py), [Batch report](../../ket-qua/batch_report.json), [Script note](../../ket-qua/script_note.md)
- [Audit log](../../ket-qua/audit_log.csv), [Fix log](../../ket-qua/fix_log.csv), [Batch report sau sửa](../../ket-qua/batch_report_sau_sua.json)
- [Model defect report](../../ket-qua/model_defect_report.md), [Tickets](../../ket-qua/tickets/)
- [QC](../../ket-qua/qc.csv), [Decision](../../ket-qua/decision.md), [Diagnosis](../../ket-qua/diagnosis.json), [Slide](../../ket-qua/present.pdf)
