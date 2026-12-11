# TEAM · Day 25

- Mã nhóm: BTSD
- Lớp: L2A
- Nhóm trưởng: Hoàng Quang Quyền

Mỗi người sử dụng đúng mã vai trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, đảm bảo mỗi lô được xử lý bởi 3 thành viên khác nhau.

## Thành viên

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 202603082 | Hoàng Quang Quyền | P1 | Nhóm trưởng, Script & Algorithm |
| 202603172 | Hoàng Kim Chi | P2 | Guideline & Audit Plan |
| 202603092 | Hồ Đăng Mạnh | P3 | Audit Log & Model Defect |
| 202603085 | Phạm Gia Bách | P4 | QC & Decision |

## Chia vòng

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

## Phân công trách nhiệm

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P2 – Hoàng Kim Chi |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P1 – Hoàng Quang Quyền |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 – Hồ Đăng Mạnh |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 – Phạm Gia Bách |
| Điều phối tiến độ, tổng hợp kết quả, quản lý GitHub | P1 – Hoàng Quang Quyền |
| Báo cáo, slide và phản biện | Cả nhóm |

## Nguyên tắc phối hợp

- Máy chung do P1 quản lý, lưu đủ 6 lô dữ liệu.
- Ngân sách Audit tối đa 40 lượt mở box cho toàn nhóm.
- Mọi thao tác mở box và sửa nhãn phải được ghi vào nhật ký.
- Người sửa và người xác minh phải khác nhau.
- QC cuối thực hiện riêng, tối thiểu 60 box.
- Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
- Tuân thủ [RULES](RULES.md) và các mốc Git trong [SUBMISSION](SUBMISSION.md).

## Đối chiếu MSSV gốc

Mã số trong bảng Thành viên dùng cho labkit.

- 202603082: 2A202603082
- 202603172: 2A202603172
- 202603092: 2A202603092
- 202603085: 2A202603085
