# BÁO CÁO CÁ NHÂN — HOÀNG KIM CHI

**Day 25 · Batch Audit · BTSD · L2A**  
**MSSV:** 03172 (5 số cuối)  
**Mã vai:** P2  
**Phần việc được giao:** Guideline, audit plan, mã lỗi và luật quyết định.  
**Cơ sở tổng hợp:** `lock-d25` — `0460349`.

## 1. Phần việc và kết quả

Theo TEAM.md, P2 phụ trách guideline, audit plan, mã lỗi và luật quyết định. Kế hoạch T4 phân bổ 10 mẫu Audit; ở T6, P2 được phân công 15/60 mẫu Auto QC. Kết quả QC do thuật toán sinh, mã vai là người phụ trách. Nhóm hiệu chỉnh 325 box và giảm 1.483 → 1.327 cờ (10,52%); cảnh báo cấp lô giảm 5 → 1.

Audit Log có 10 dòng phân công P2, đều được đánh dấu SIMULATED - test only trong bản khóa. Các nhận xét dưới đây là phân tích số liệu nhóm, không khẳng định P2 đã thực hiện lượt mở hay quan sát trực tiếp.

## 2. Phiếu cá nhân theo từng vòng

| Phần | Kết luận phân tích | Dấu hiệu từ hồ sơ | Cần xem thêm / làm tiếp |
|---|---|---|---|
| T1 — s02f09 | Pre-label có thể giảm công sửa nhưng cần QC. | Chi phí quy đổi 10,1 so với vẽ mới 17; tiết kiệm 40,6%. p2 có score 0,9357 nhưng còn E7. | Xác nhận snapshot Day 24, không coi là gold. |
| Vòng 1 — lo3, lo4 | lo3 không có bất thường cấp lô; lo4 ưu tiên L-SIZE Car. | lo3 217 cờ; lo4 135/135 Car ngoài Bảng 4.3 theo script. | So sánh median kích thước giữa các lô cùng class. |
| Vòng 2 — lo1, lo2 | Giữ lo1 gốc; lo2 ưu tiên sửa chiều cao Cyclist có điều kiện. | lo2 Cyclist 27 → 23 cờ; 10 box được đổi hình học. | Kiểm lại s01f44:p6, s03f33:p6; các dòng P2 mô phỏng chưa phải bằng chứng. |
| Vòng 3 — lo6 | Cảnh báo L-Z cấp lô đã giảm nhưng cần rà sai lệch còn lại. | lo6 314 → 233 cờ; s01f43:p30 và s01f56:p31 còn E2,E3,E7. | Đối chiếu hai box khác sau sửa; ghi nhận quan sát thật nếu thực hiện. |
| Cảnh báo có khả năng nhầm | Chưa kết luận false positive. | lo2 Pedestrian: 13/13 nằm trong Bảng 4.3 nhưng có cảnh báo L-SIZE do khác nhóm đối chứng. Đây là nghi vấn false positive, chưa có xác minh trực quan. | Kiểm chứng trực quan và đối chiếu số đo. |
| Box cần xem lại trước khi giữ/sửa | Ứng viên phân tích, chưa xác nhận quyết định cá nhân trước đó. | lo2 `s03f33:p6` (Cyclist) là ứng viên xem lại: E2,E3 trước và sau scale. Chưa có ghi nhận cá nhân đáng tin cậy rằng đã định giữ rồi tự sửa box này. | Xác minh trên đúng phiên bản cuboid và ghi bằng chứng thật. |

## 3. Điều còn phân vân sau đối chiếu

Ngưỡng so sánh liên lô phải đi cùng khoảng kích thước hợp lệ, số mẫu và mức phân tán; không nên kết luận từ median đơn lẻ. Chưa có đáp án coach để xác nhận.

## 4. Exit ticket

**Câu 1. Lỗi cả lô khác lỗi một box thế nào? Nêu mã và số đo.**

L-SIZE ở lo4 là bất thường kích thước trên nhiều Car: 135/135 Car ngoài Bảng 4.3 theo script; E3 ở một box chỉ là lỗi/cờ kích thước riêng lẻ. Có thể kiểm lại bằng script_note.md và báo cáo batch.

**Câu 2. Bằng chứng nào để giữ hay hoàn tác phép sửa?**

lo2 Cyclist giảm 27 → 23 cờ sau scale h có điều kiện nhưng còn L-SIZE. Không tiếp tục scale đại trà nếu bằng chứng chưa đủ; kiểm hai box khác s01f05:p3 và s01f44:p34, xem đáy và chiều cao. Đây là các ứng viên xác minh, chưa phải quan sát đã thực hiện.

**Câu 3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, chọn gì và ghi ở đâu?**

Kiểm toàn bộ 7 box, chọn **Hold** vì không đủ tối thiểu 8 mẫu/lô. Ghi lý do thiếu mẫu vào trường `qc_shortfall` của lô trong `ket-qua/diagnosis.json` (ví dụ “Còn 7 box trong bán kính 50 m sau sửa”), đồng thời ghi số mẫu thực tế và quyết định Hold trong `decision.md`. Bổ sung mẫu từ lô khác nếu cần đủ tổng 60 và còn đủ dữ liệu; giữ Hold cho lô thiếu mẫu đến lúc nộp.

## 5. Bằng chứng tham chiếu

- [TEAM.md](../../TEAM.md) · [Audit plan](../../ket-qua/audit_plan.md)
- [Prelabel report](../../ket-qua/prelabel_report.md) · [Script note](../../ket-qua/script_note.md)
- [Batch report](../../ket-qua/batch_report.json) · [Batch report sau sửa](../../ket-qua/batch_report_sau_sua.json)
- [Audit log](../../ket-qua/audit_log.csv) · [Fix log](../../ket-qua/fix_log.csv)
- [Model defect report](../../ket-qua/model_defect_report.md) · [QC](../../ket-qua/qc.csv) · [Decision](../../ket-qua/decision.md)

Báo cáo tổng hợp theo dữ liệu và phân công đã khóa; thành viên cần xác nhận phần tự đánh giá trước khi nộp cá nhân.
