# Ghi chú script · Nhóm BTSD

## 1. Quy tắc đo cả batch

Script kiểm tra bốn nhóm lỗi hệ thống:
L-Z, L-SIZE, L-XY và L-YAW.

Sử dụng median, MAD, tỷ lệ bất thường,
đối chứng theo class và theo lô.

Ngưỡng áp dụng theo audit_plan.md.

Kết quả:
- 1060/1092 box trong phạm vi 50 m.
- 1483 cờ kiểm tra từng box.
- 5 cảnh báo batch trên 4/6 lô.
- lo4: 135/135 Car ngoài Bảng 4.3.
- lo6: sai lệch Z bổ sung khoảng 0.439 m
  trên cả Car và Cyclist.

## 2. Cảnh báo có khả năng nhầm

lo2 Pedestrian có 13/13 box trong
Bảng 4.3 nhưng vẫn bị cảnh báo L-SIZE
do khác biệt với lô đối chứng.

lo5 Pedestrian có mẫu nhỏ và độ phân tán
cao, cần kiểm chứng trước khi sửa.

Chưa xác nhận false positive bằng CVAT.

## 3. Hạn chế và cách kiểm chứng

Script chưa phát hiện cảnh báo L-XY
hoặc L-YAW trong lần chạy đầu tiên.
Điều này không chứng minh hai lỗi
trên không tồn tại.

Cần rà độ phủ của các phép đo,
kiểm tra box ngẫu nhiên và box nghi vấn.

Không tự động sửa khi chưa có bằng chứng.
Sau khi sửa phải đo lại và xác minh
ít nhất hai box khác.
