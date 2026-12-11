# BÁO CÁO CÁ NHÂN — HỒ ĐĂNG MẠNH

**Day 25 · Batch Audit · BTSD · L2A**  
**MSSV:** 03092 (5 số cuối)  
**Mã vai:** P3  
**Phần việc được giao:** Audit log, fix log, báo cáo lỗi model và phiếu lỗi.  
**Cơ sở tổng hợp:** `lock-d25` — `0460349`.

## 1. Phần việc và kết quả

Theo TEAM.md, P3 phụ trách audit log, fix log, báo cáo lỗi model và phiếu lỗi. Kế hoạch T4 phân bổ 12 mẫu Audit; ở T6, P3 được phân công 15/60 mẫu Auto QC. Kết quả QC do thuật toán sinh, mã vai là người phụ trách. Nhóm hiệu chỉnh 325 box và giảm 1.483 → 1.327 cờ (10,52%); cảnh báo cấp lô giảm 5 → 1.

Audit Log có 12 dòng phân công P3, đều được đánh dấu SIMULATED - test only trong bản khóa. Các nhận xét dưới đây là phân tích số liệu nhóm, không khẳng định P3 đã thực hiện lượt mở hay quan sát trực tiếp.

## 2. Phiếu cá nhân theo từng vòng

| Phần | Kết luận phân tích | Dấu hiệu từ hồ sơ | Cần xem thêm / làm tiếp |
|---|---|---|---|
| T1 — s02f09 | Pre-label có thể giảm công sửa nhưng cần QC. | Chi phí quy đổi 10,1 so với vẽ mới 17; tiết kiệm 40,6%. p2 có score 0,9357 nhưng còn E7. | Xác nhận snapshot Day 24, không coi là gold. |
| Vòng 1 — lo5 | Ưu tiên đánh giá Pedestrian vì có L-Z và L-SIZE. | 10 Pedestrian được sửa; cờ class 15 → 9. | Lưu ý mẫu nhỏ, kiểm tác động của scale chiều dài và dịch Z. |
| Vòng 2 — lo3, lo4 | lo3 giữ gốc; lo4 thử scale theo ba trục Car. | lo4 Car 277 → 212 cờ, 135 box đổi. | Rà s05f09:p1, s03f52:p27; dòng mô phỏng không xác nhận quan sát. |
| Vòng 3 — lo1, lo2 | lo1 không có sửa; lo2 còn L-SIZE sau V5. | lo2 125 → 121 cờ toàn lô; hai mẫu R3 Cyclist vẫn có E3. | Rà s01f05:p3 và s01f44:p34 trước khi đề nghị thêm phép sửa. |
| Cảnh báo có khả năng nhầm | Chưa kết luận false positive. | lo2 Pedestrian có 13/13 box trong khoảng kích thước Bảng 4.3 nhưng bị L-SIZE; cần kiểm bias nhóm đối chứng, chưa xác nhận false positive. | Kiểm chứng trực quan và đối chiếu số đo. |
| Box cần xem lại trước khi giữ/sửa | Ứng viên phân tích, chưa xác nhận quyết định cá nhân trước đó. | lo4 `s04f27:p11` là ứng viên cần rà lại sau scale: E3 trước sửa, E3,E7 sau sửa. Chưa có bằng chứng cá nhân về việc định giữ nguyên rồi sửa. | Xác minh trên đúng phiên bản cuboid và ghi bằng chứng thật. |

## 3. Điều còn phân vân sau đối chiếu

Audit Log có 30 dòng mô phỏng và 6 dòng ghi nhận Human review; cần tách rõ khi tổng hợp ngân sách. Cột rechecked chưa đầy đủ. Chưa có kết quả coach để đánh giá lỗi thật.

## 4. Exit ticket

**Câu 1. Lỗi cả lô khác lỗi một box thế nào? Nêu mã và số đo.**

L-SIZE của lo4 là dấu hiệu lặp trên nhiều Car: 135/135 ngoài Bảng 4.3 theo script. E3 của một box có thể xuất phát từ hình dạng riêng của vật thể. Kiểm chứng bằng batch_report.json và fix_log.csv.

**Câu 2. Bằng chứng nào để giữ hay hoàn tác phép sửa?**

Lo4 Car giảm 277 → 212 cờ sau scale L/W/H 1,141/1,168/1,174. Xem thêm s02f06:p15 và s02f27:p12 trên bản cuối để kiểm kích thước, tâm và đáy; nếu phát hiện lỗi mới nghiêm trọng thì hoàn tác. Hai box là mẫu R3 được giao, không phải kết quả quan sát đã xác nhận.

**Câu 3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, chọn gì và ghi ở đâu?**

Kiểm toàn bộ 7 box, chọn **Hold** vì không đủ tối thiểu 8 mẫu/lô. Ghi lý do thiếu mẫu vào trường `qc_shortfall` của lô trong `ket-qua/diagnosis.json` (ví dụ “Còn 7 box trong bán kính 50 m sau sửa”), đồng thời ghi số mẫu thực tế và quyết định Hold trong `decision.md`. Bổ sung mẫu từ lô khác nếu cần đủ tổng 60 và còn đủ dữ liệu; giữ Hold cho lô thiếu mẫu đến lúc nộp.

## 5. Bằng chứng tham chiếu

- [TEAM.md](../../TEAM.md) · [Audit plan](../../ket-qua/audit_plan.md)
- [Prelabel report](../../ket-qua/prelabel_report.md) · [Script note](../../ket-qua/script_note.md)
- [Batch report](../../ket-qua/batch_report.json) · [Batch report sau sửa](../../ket-qua/batch_report_sau_sua.json)
- [Audit log](../../ket-qua/audit_log.csv) · [Fix log](../../ket-qua/fix_log.csv)
- [Model defect report](../../ket-qua/model_defect_report.md) · [QC](../../ket-qua/qc.csv) · [Decision](../../ket-qua/decision.md)

Báo cáo tổng hợp theo dữ liệu và phân công đã khóa; thành viên cần xác nhận phần tự đánh giá trước khi nộp cá nhân.
