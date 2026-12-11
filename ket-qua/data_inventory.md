# Day 25 · Kiểm kê dữ liệu đầu vào · BTSD (L2A)

Nguồn: gói sáu lô Day 25 của Coach. Số lượng tính trực tiếp từ nhãn nháp và ZIP CVAT trước khi sửa.

| Lô | Frame LiDAR | Ảnh camera | Cuboid nháp | Car | Truck | Bus | Cyclist | Pedestrian |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| lo1 | 6 | 42 | 220 | 142 | 0 | 0 | 69 | 9 |
| lo2 | 6 | 42 | 145 | 82 | 11 | 4 | 34 | 14 |
| lo3 | 6 | 42 | 183 | 138 | 0 | 0 | 38 | 7 |
| lo4 | 6 | 42 | 170 | 135 | 0 | 0 | 30 | 5 |
| lo5 | 6 | 42 | 182 | 123 | 0 | 0 | 49 | 10 |
| lo6 | 6 | 42 | 192 | 128 | 0 | 0 | 59 | 5 |
| Tổng | 36 | 252 | 1092 | 748 | 11 | 4 | 279 | 50 |

## Kiểm tra cấu trúc

Đã đối chiếu ID frame giữa nhãn nháp, BIN và PCD; kiểm số ảnh từng frame, calibration theo sequence, CRC ZIP, mã box nếu có và tính hợp lệ cơ bản của số liệu hình học.

- Không thấy lỗi cấu trúc nào khác trong phạm vi trên.
- `lo2`: 145/145 cuboid nháp không có `pp_id` trong JSON nguồn; không tự điền vào dữ liệu gốc.

Đây là kiểm kê đầu vào, chưa xác minh cuboid đúng hay sai trên CVAT và chưa quyết định Release/Hold/Rework. Báo cáo T1 (`prelabel_report.md`) còn cần so cùng một frame với bản sửa và bản Day 24 v1.
