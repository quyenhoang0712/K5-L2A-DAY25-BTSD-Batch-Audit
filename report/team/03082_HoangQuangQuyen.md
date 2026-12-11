# BÁO CÁO CÁ NHÂN — HOÀNG QUANG QUYỀN

**Day 25 · Batch Audit · BTSD · L2A**  
**MSSV:** 03082 (5 số cuối)  
**Mã vai:** P1  
**Phần việc được giao:** Điều phối nhóm, script và thuật toán; tổng hợp GitHub.  
**Cơ sở tổng hợp:** `lock-d25` — `0460349`.

## 1. Phần việc và kết quả

Theo TEAM.md, P1 phụ trách điều phối nhóm, script và thuật toán; tổng hợp GitHub. Kế hoạch T4 phân bổ 6 mẫu Audit; ở T6, P1 được phân công 15/60 mẫu Auto QC. Kết quả QC do thuật toán sinh, mã vai là người phụ trách. Nhóm hiệu chỉnh 325 box và giảm 1.483 → 1.327 cờ (10,52%); cảnh báo cấp lô giảm 5 → 1.

Audit Log ghi 6 dòng Human review mang mã P1; nội dung được trích lại từ hồ sơ, không phải xác nhận độc lập của người lập báo cáo.

## 2. Phiếu cá nhân theo từng vòng

| Phần | Kết luận phân tích | Dấu hiệu từ hồ sơ | Cần xem thêm / làm tiếp |
|---|---|---|---|
| T1 — s02f09 | Pre-label có thể giảm công sửa nhưng cần QC. | Chi phí quy đổi 10,1 so với vẽ mới 17; tiết kiệm 40,6%. p2 có score 0,9357 nhưng còn E7. | Xác nhận snapshot Day 24, không coi là gold. |
| Vòng 1 — lo1, lo2 | lo1 không có cảnh báo cấp lô; lo2 cần phân tích L-SIZE. | lo1 309 cờ; lo2 Cyclist 27 cờ trước sửa. | So sánh theo class và phân bố chiều cao; tránh scale toàn lô. |
| Vòng 2 — lo6 | Adaptive Z là phương án V5; phải đánh giá cờ mới. | Car 252 → 188, Cyclist 55 → 38; bốn dòng Human review P1 ghi OK. | Xác nhận đang xem đúng bản trước/sau; rà E7 mới tại s03f57:p39. |
| Vòng 3 — lo5 | Phép sửa Pedestrian giảm cờ nhưng chưa loại hết E2. | s01f18:p12 và s01f40:p23 được ghi OK trong log P1; Auto QC sau sửa vẫn E2. | Đo khoảng cách đáy–mặt đường và đối chiếu độc lập. |
| Cảnh báo có khả năng nhầm | Chưa kết luận false positive. | lo5 `s01f18:p12` còn E2 nhưng có ghi nhận OK. Đây là bất đồng giữa cờ và nhận xét, chưa đủ đo đáy box để xác nhận cờ nhầm. | Kiểm chứng trực quan và đối chiếu số đo. |
| Box cần xem lại trước khi giữ/sửa | Ứng viên phân tích, chưa xác nhận quyết định cá nhân trước đó. | lo6 `s03f57:p39` là ứng viên cần sửa/đánh giá lại: cờ E2 chuyển thành E2,E7 sau hiệu chỉnh; chưa có bằng chứng cá nhân xác nhận trước đó định giữ nguyên. | Xác minh trên đúng phiên bản cuboid và ghi bằng chứng thật. |

## 3. Điều còn phân vân sau đối chiếu

Cần ưu tiên kiểm tra tác động phụ của dịch Z, vì số cờ toàn lô giảm nhưng một vài box vẫn sinh E7. Chưa có đáp án coach để đối chiếu.

## 4. Exit ticket

**Câu 1. Lỗi cả lô khác lỗi một box thế nào? Nêu mã và số đo.**

L-Z tại lo6 xuất hiện trên Car và Cyclist, báo cáo đo sai lệch bổ sung khoảng 0,439 m; khác E2 của một cuboid riêng lẻ. Xem batch_report.json và script_note.md để kiểm chứng.

**Câu 2. Bằng chứng nào để giữ hay hoàn tác phép sửa?**

Lo6 Car giảm 252 → 188 cờ, Cyclist giảm 55 → 38. Giữ phép dịch có điều kiện nếu không tăng lỗi quan trọng; kiểm ít nhất hai box khác, ví dụ s01f43:p30 và s01f56:p31 trên bản V5, đối chiếu đáy với mặt đường. Hai ví dụ này là mẫu được phân công, không phải lượt đã xác nhận.

**Câu 3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, chọn gì và ghi ở đâu?**

Kiểm toàn bộ 7 box, chọn **Hold** vì không đủ tối thiểu 8 mẫu/lô. Ghi lý do thiếu mẫu vào trường `qc_shortfall` của lô trong `ket-qua/diagnosis.json` (ví dụ “Còn 7 box trong bán kính 50 m sau sửa”), đồng thời ghi số mẫu thực tế và quyết định Hold trong `decision.md`. Bổ sung mẫu từ lô khác nếu cần đủ tổng 60 và còn đủ dữ liệu; giữ Hold cho lô thiếu mẫu đến lúc nộp.

## 5. Bằng chứng tham chiếu

- [TEAM.md](../../TEAM.md) · [Audit plan](../../ket-qua/audit_plan.md)
- [Prelabel report](../../ket-qua/prelabel_report.md) · [Script note](../../ket-qua/script_note.md)
- [Batch report](../../ket-qua/batch_report.json) · [Batch report sau sửa](../../ket-qua/batch_report_sau_sua.json)
- [Audit log](../../ket-qua/audit_log.csv) · [Fix log](../../ket-qua/fix_log.csv)
- [Model defect report](../../ket-qua/model_defect_report.md) · [QC](../../ket-qua/qc.csv) · [Decision](../../ket-qua/decision.md)

Báo cáo tổng hợp theo dữ liệu và phân công đã khóa; thành viên cần xác nhận phần tự đánh giá trước khi nộp cá nhân.
