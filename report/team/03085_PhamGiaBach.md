# BÁO CÁO CÁ NHÂN — PHẠM GIA BÁCH

**Day 25 · Batch Audit · BTSD · L2A**  
**MSSV:** 03085 (5 số cuối)  
**Mã vai:** P4  
**Phần việc được giao:** QC cuối, tổng hợp decision và diagnosis.  
**Cơ sở tổng hợp:** `lock-d25` — `0460349`.

## 1. Phần việc và kết quả

Theo TEAM.md, P4 phụ trách qC cuối, tổng hợp decision và diagnosis. Kế hoạch T4 phân bổ 8 mẫu Audit; ở T6, P4 được phân công 15/60 mẫu Auto QC. Kết quả QC do thuật toán sinh, mã vai là người phụ trách. Nhóm hiệu chỉnh 325 box và giảm 1.483 → 1.327 cờ (10,52%); cảnh báo cấp lô giảm 5 → 1.

Audit Log có 8 dòng phân công P4, đều được đánh dấu SIMULATED - test only trong bản khóa. Các nhận xét dưới đây là phân tích số liệu nhóm, không khẳng định P4 đã thực hiện lượt mở hay quan sát trực tiếp.

## 2. Phiếu cá nhân theo từng vòng

| Phần | Kết luận phân tích | Dấu hiệu từ hồ sơ | Cần xem thêm / làm tiếp |
|---|---|---|---|
| T1 — s02f09 | Pre-label có thể giảm công sửa nhưng cần QC. | Chi phí quy đổi 10,1 so với vẽ mới 17; tiết kiệm 40,6%. p2 có score 0,9357 nhưng còn E7. | Xác nhận snapshot Day 24, không coi là gold. |
| Vòng 1 — lo6 | L-Z có tính hệ thống trên Car và Cyclist. | Sai lệch bổ sung khoảng 0,439 m; lo6 ban đầu 314 cờ. | Đo residual trục Z và đánh giá dịch có điều kiện. |
| Vòng 2 — lo5 | Pedestrian có dấu hiệu L-SIZE và L-Z; phép sửa cần hạn chế theo class. | 10 box đổi, cờ Pedestrian 15 → 9. | Rà s02f33:p18 và s05f19:p7; các dòng P4 mô phỏng chưa xác nhận quan sát. |
| Vòng 3 — lo3, lo4 | lo3 giữ gốc; lo4 hết cảnh báo cấp lô nhưng còn cờ cấp box. | lo4 304 → 239 cờ toàn lô; QC cuối 10/10 mẫu có cờ. | Rà E3/E7 và phân biệt lỗi chung model với lỗi đặc thù lô. |
| Cảnh báo có khả năng nhầm | Chưa kết luận false positive. | lo4 đã hết cảnh báo L-SIZE cấp lô nhưng 10/10 mẫu Auto QC vẫn có cờ. Cần đánh giá ngưỡng và lỗi model chung; chưa đủ cơ sở gọi cờ nào là nhầm. | Kiểm chứng trực quan và đối chiếu số đo. |
| Box cần xem lại trước khi giữ/sửa | Ứng viên phân tích, chưa xác nhận quyết định cá nhân trước đó. | lo5 `s01f40:p23` là ứng viên phân tích tác động phụ: E3 trước sửa, E2 sau sửa. Không có bằng chứng cá nhân P4 về việc định giữ rồi sửa box này. | Xác minh trên đúng phiên bản cuboid và ghi bằng chứng thật. |

## 3. Điều còn phân vân sau đối chiếu

QC có 49/60 box bị gắn cờ và 11/60 không cờ. Việc quy ước mọi cờ là chinh khiến cả sáu lô Rework; cần phân biệt kết quả thuật toán với lỗi thật và giữ nguyên bản khóa trước khi có bằng chứng mới.

## 4. Exit ticket

**Câu 1. Lỗi cả lô khác lỗi một box thế nào? Nêu mã và số đo.**

L-Z ở lo6 là lệch lặp lại trên Car và Cyclist, đo được sai lệch bổ sung khoảng 0,439 m; E2 là cờ đáy box lệch mặt đường ở một cuboid. Có thể đối chiếu batch_report.json và script_note.md.

**Câu 2. Bằng chứng nào để giữ hay hoàn tác phép sửa?**

Lo5 Pedestrian giảm 15 → 9 cờ sau scale chiều dài 0,733 và dịch Z −0,325 m. Kiểm hai box khác s01f18:p12, s01f40:p23; log P1 ghi OK nhưng Auto QC còn E2, nên cần đo lại đáy trước khi kết luận giữ hoặc rollback.

**Câu 3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, chọn gì và ghi ở đâu?**

Kiểm toàn bộ 7 box, chọn **Hold** vì không đủ tối thiểu 8 mẫu/lô. Ghi lý do thiếu mẫu vào trường `qc_shortfall` của lô trong `ket-qua/diagnosis.json` (ví dụ “Còn 7 box trong bán kính 50 m sau sửa”), đồng thời ghi số mẫu thực tế và quyết định Hold trong `decision.md`. Bổ sung mẫu từ lô khác nếu cần đủ tổng 60 và còn đủ dữ liệu; giữ Hold cho lô thiếu mẫu đến lúc nộp.

## 5. Bằng chứng tham chiếu

- [TEAM.md](../../TEAM.md) · [Audit plan](../../ket-qua/audit_plan.md)
- [Prelabel report](../../ket-qua/prelabel_report.md) · [Script note](../../ket-qua/script_note.md)
- [Batch report](../../ket-qua/batch_report.json) · [Batch report sau sửa](../../ket-qua/batch_report_sau_sua.json)
- [Audit log](../../ket-qua/audit_log.csv) · [Fix log](../../ket-qua/fix_log.csv)
- [Model defect report](../../ket-qua/model_defect_report.md) · [QC](../../ket-qua/qc.csv) · [Decision](../../ket-qua/decision.md)

Báo cáo tổng hợp theo dữ liệu và phân công đã khóa; thành viên cần xác nhận phần tự đánh giá trước khi nộp cá nhân.
