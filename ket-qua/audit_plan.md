# Kế hoạch kiểm định · Nhóm BTSD

## 1. Giả thuyết

- H1 (L-Z): Một lô có Car hoặc Cyclist bị lệch
  độ cao có hệ thống. Bác bỏ nếu trung vị sai lệch
  đáy so với mặt đất không vượt 0.3 m hoặc dưới
  60% box lệch cùng chiều.

- H2 (L-SIZE): Một lô có kích thước cuboid bất
  thường theo class. Bác bỏ nếu trung vị kích thước
  lệch không quá 15% so với các lô còn lại và tỷ lệ
  ngoài Bảng 4.3 không tăng quá 20 điểm phần trăm.

- H3 (L-XY): Một lô có tâm cuboid bị dịch chuyển
  có hệ thống. Bác bỏ nếu độ lớn vector trung vị
  sai lệch XY không vượt 0.3 m hoặc dưới 60% box
  có độ lệch cùng hướng.

- H4 (L-YAW): Một lô có Cyclist quay ngược bất
  thường so với Car gần nhất trong 8 m. Bác bỏ
  cảnh báo nếu tỷ lệ lệch yaw trên 135 độ không
  cao hơn trung vị các lô khác ít nhất 20 điểm
  phần trăm. Cần camera xác nhận hướng thực tế.

Các giả thuyết được áp dụng cho cả 6 lô,
chưa gán trước lỗi cụ thể cho bất kỳ lô nào.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy z - h/2 | Tất cả | README | Lệch trên 0.3 m |
| Đáy trừ ground_z | Tất cả | Mặt đất cục bộ | Median tuyệt đối trên 0.3 m |
| Tỷ lệ lệch đáy cùng chiều | Tất cả | Các box cùng class | >= 60% |
| Median dài, rộng, cao | Tất cả | Các lô khác | Lệch trên 15% |
| Tỷ lệ ngoài Bảng 4.3 | Tất cả | Khoảng kích thước chuẩn | Tăng trên 20 điểm % |
| Vector lệch tâm XY | Tất cả | Tâm cụm điểm LiDAR | Trên 0.3 m |
| Tỷ lệ lệch tâm cùng hướng | Tất cả | Vector lệch trung vị | >= 60% |
| Tỷ lệ Cyclist ngược hướng | Cyclist | Car gần nhất trong 8 m | Yaw > 135 độ, tỷ lệ tăng >= 20 điểm % |
| Tỷ lệ cảnh báo E1-E8 | Tất cả | Các lô khác | Thống kê bất thường |

Đáy tham chiếu theo README:
Car -1.74 m; Truck -1.65 m; Bus -1.73 m;
Cyclist -1.56 m; Pedestrian -1.46 m.

Sử dụng median và MAD để giảm ảnh hưởng ngoại lệ.
So sánh theo class, không gộp các class khác nhau.
Đối chiếu theo frame để kiểm tra tính lặp lại.

Mẫu đủ điều kiện kết luận tự động:
ít nhất 10 box có phép đo hợp lệ,
xuất hiện trên ít nhất 3 frame.

Truck và Bus chỉ có ở lo2 nên không có đối chứng
cùng class giữa các lô. Ưu tiên Bảng 4.3, mặt đất,
LiDAR và kiểm chứng thủ công.

Thiếu điểm LiDAR hoặc ground_z không hợp lệ:
ghi N/A, không tự coi box đúng hoặc sai.

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | 1 | 7 |
| lo2 | 0 | 4 | 2 | 1 | 7 |
| lo3 | 0 | 4 | 2 | 1 | 7 |
| lo4 | 0 | 4 | 2 | 0 | 6 |
| lo5 | 0 | 4 | 2 | 0 | 6 |
| lo6 | 0 | 4 | 2 | 1 | 7 |
| **Cộng** | **0** | **24** | **12** | **4** | **40** |

Cách chọn box:
- Seed: 82.
- Mỗi lô chọn 1 box ngẫu nhiên để đối chứng.
- Nếu nghi lỗi cả lô, mở thêm tối đa 3 box
  có bằng chứng thống kê mạnh nhất.
- Ưu tiên các frame và khoảng cách khác nhau.
- Sau sửa, xác minh ít nhất 2 box khác.
- Dự phòng dùng khi bằng chứng còn mâu thuẫn.
- Mỗi lượt mở ghi opened=Y trong audit_log.csv.
- Không vượt tổng ngân sách 40.
- QC T6 là lượt kiểm riêng, không tính vào 40.

## 4. Khi nào dừng, khi nào kết luận

- Không sửa lô chỉ dựa trên cảnh báo script.
- Lỗi hệ thống cần đủ mẫu, xuất hiện trên nhiều
  frame, có dấu hiệu cùng chiều và khác biệt rõ
  so với các lô còn lại.
- Xác minh thực tế trước khi sửa hàng loạt.
- Với L-YAW, cần kiểm tra camera ít nhất 2 lần.
- Nếu không có cảnh báo hệ thống, vẫn mở ít nhất
  1 box ngẫu nhiên để kiểm tra nguy cơ bỏ sót.
- Chỉ áp dụng phép sửa cho class và phạm vi
  đã được xác minh.
- Giữ nguyên dữ liệu pre-label gốc.
- Đo lại toàn bộ chỉ số sau sửa.
- Hoàn tác nếu phép sửa làm chất lượng giảm.
- Bằng chứng không đủ: Hold.
- Lỗi chung của model ở nhiều lô: ghi phiếu lỗi
  và xét Release theo bảng quyết định README.
- Lỗi cả lô vẫn tồn tại sau sửa: Rework.
- Không còn lỗi cả lô: xét Release.
- Quyết định cuối phải dựa trên QC T6
  tối thiểu 60 box, ít nhất 8 box mỗi lô.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- Chưa có.
