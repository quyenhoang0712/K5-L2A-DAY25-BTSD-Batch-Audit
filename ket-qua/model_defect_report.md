# Báo cáo lỗi model · Nhóm BTSD

## 1. Tóm tắt

Nhóm kiểm tra 6 lô gồm 36 frame và phát hiện
các dấu hiệu bất thường về kích thước và độ cao cuboid
tại lo2, lo4, lo5 và lo6.
Phiên bản hiệu chỉnh V5 thay đổi 325 box,
giảm số cờ tự động từ 1483 xuống 1327
(tương đương 10.52%).
Cảnh báo cấp lô giảm từ 5 xuống 1,
còn lại L-SIZE tại lo2.
Kết quả này phản ánh cải thiện theo Auto QC,
chưa phải độ chính xác so với Ground Truth.

## 2. Lỗi theo class × khoảng cách × batch

Đơn vị: số cờ Auto QC trước → sau sửa.
Một box có thể mang nhiều cờ.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 48 → 48 | 86 → 86 | 77 → 77 | Auto QC |
| lo1 | Cyclist | 16 → 16 | 53 → 53 | 18 → 18 | Auto QC |
| lo1 | Pedestrian | 1 → 1 | 5 → 5 | 5 → 5 | Auto QC |
| lo2 | Bus | 0 → 0 | 0 → 0 | 3 → 3 | Auto QC |
| lo2 | Car | 30 → 30 | 30 → 30 | 25 → 25 | Auto QC |
| lo2 | Cyclist | 1 → 1 | 17 → 15 | 9 → 7 | Auto QC |
| lo2 | Pedestrian | 1 → 1 | 0 → 0 | 2 → 2 | Auto QC |
| lo2 | Truck | 3 → 3 | 4 → 4 | 0 → 0 | Auto QC |
| lo3 | Car | 46 → 46 | 66 → 66 | 76 → 76 | Auto QC |
| lo3 | Cyclist | 4 → 4 | 11 → 11 | 10 → 10 | Auto QC |
| lo3 | Pedestrian | 0 → 0 | 2 → 2 | 2 → 2 | Auto QC |
| lo4 | Car | 65 → 51 | 107 → 86 | 105 → 75 | Auto QC |
| lo4 | Cyclist | 5 → 5 | 15 → 15 | 3 → 3 | Auto QC |
| lo4 | Pedestrian | 0 → 0 | 1 → 1 | 3 → 3 | Auto QC |
| lo5 | Car | 46 → 46 | 59 → 59 | 65 → 65 | Auto QC |
| lo5 | Cyclist | 5 → 5 | 14 → 14 | 10 → 10 | Auto QC |
| lo5 | Pedestrian | 4 → 1 | 8 → 6 | 3 → 2 | Auto QC |
| lo6 | Car | 74 → 53 | 99 → 75 | 79 → 60 | Auto QC |
| lo6 | Cyclist | 11 → 7 | 37 → 28 | 7 → 3 | Auto QC |
| lo6 | Pedestrian | 0 → 0 | 5 → 5 | 2 → 2 | Auto QC |

Nguồn: flags.csv, flags_sau_sua.csv và prelabel/fixed JSON.

Số cờ không ghép được với box trong phạm vi 50 m:
trước 0, sau 0.
Các cờ này không được đưa vào bảng khoảng cách.

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân giả thuyết | Bằng chứng |
|---|---|---|
| lo1 | Chưa xác định | Không có cảnh báo cấp lô; vẫn có cờ cấp box |
| lo2 | Model | Cyclist có dấu hiệu thiếu chiều cao; L-SIZE còn tồn tại sau V5 |
| lo3 | Chưa xác định | Không có cảnh báo cấp lô; vẫn có cờ cấp box |
| lo4 | Model | Car có dấu hiệu co kích thước; 135 box được scale theo ba trục |
| lo5 | Model / cảm biến | Pedestrian có dấu hiệu sai chiều dài và độ cao; 10 box được hiệu chỉnh |
| lo6 | Model / cảm biến | Sai lệch độ cao có tính hệ thống trên Car và Cyclist; adaptive Z correction |

Các nguyên nhân trên là giả thuyết dựa trên phân bố lỗi
và phản ứng sau hiệu chỉnh. Chưa đủ bằng chứng để
loại trừ sai lệch cảm biến hoặc quy trình prelabel.

## 4. So với Day 24

Day 24 tập trung kiểm tra và sửa cuboid trong chuỗi
gán nhãn, còn Day 25 tập trung phát hiện xu hướng
bất thường lặp lại trên nhiều box và nhiều frame.

Các loại lỗi hình học như E2, E3 và E7 có thể xuất hiện
ở cả nhãn người và kết quả model. Khác biệt cần phân tích
là tính hệ thống theo class, frame và batch.

Nhóm chưa có đối chiếu định lượng đầy đủ với kết quả
Day 24 cuối cùng nên chưa kết luận tỷ lệ lỗi người
cao hay thấp hơn lỗi model.

## 5. Chưa xem

- Nhật ký chính thức hiện có 6/36
  dòng ghi nhận đã mở kiểm tra.
- Các mẫu chưa mở chưa được xác nhận là lỗi thật.
- L-SIZE của lo2 vẫn cần kiểm chứng thêm.
- Lỗi thiếu vật thể, sai class và hướng yaw cần đánh giá
  bằng dữ liệu trực quan, không chỉ bằng thống kê hình học.
- Các box ngoài phạm vi 50 m không thuộc bảng phân tích.
- Chưa có kết quả QC độc lập 60 box và Ground Truth cuối.
