# Pre-label có tiết kiệm công không · Nhóm BTSD

Frame Day 24 đã đo: s02f09.

Model: PointPillars Day 14, cấu hình mặc định.
Thời gian inference: 2,0 giây.

Snapshot:
- Pre-label: local/t1_pre.csv
- Sau sửa: local/t1_final.csv
- Day 24: local/day24_v1.csv
- Nguồn đối chiếu: r1_L2_T.csv (chờ xác nhận v1).

## Chi phí sửa nhãn

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa |
|---|---:|---:|---:|---:|---:|
| Pre-label → bản sửa | 11 | 2 | 17 | 4 | 10.1 |
| Pre-label → Day 24 v1 | 14 | 2 | 14 | 5 | 10.2 |
| Bản sửa → Day 24 v1 | 11 | 6 | 0 | 4 | 7.0 |

Chi phí sửa = 0.3 × xóa + 1 × thêm + 0.5 × sửa.

Vẽ mới 17 box tốn 17 đơn vị công.
Sửa pre-label tốn 10.1 đơn vị công.
Mức tiết kiệm theo phép đo: 40.6%.

Chi phí còn lại để đạt bản tham chiếu Day 24
giảm từ 10.2 xuống 7.0, tương đương 31.4%.

## Kết quả checks.py

- Tổng cuboid: 30.
- Tổng cờ cảnh báo: 33.
- Số cuboid bị cảnh báo: 20/30 (66.7%).

| Mã lỗi | Số cờ |
|---|---:|
| E7 | 15 |
| E2 | 13 |
| E3 | 2 |
| E1 | 2 |
| E6 | 1 |

E7 và E2 chiếm 84.8% tổng số cờ.

Các trường hợp cần xác minh:
- Cờ nghi bắt đúng: p26 và p28, đồng thời
  bị cảnh báo bởi bốn quy tắc.
- Lỗi script bỏ sót: chưa xác nhận.

## 3 box tôi tin (ứng viên)

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---:|---|
| s02f09 | p1 | Car | 0.9405 | Score cao, không có cờ QC |
| s02f09 | p3 | Car | 0.9292 | Score cao, không có cờ QC |
| s02f09 | p4 | Car | 0.9158 | Score cao, không có cờ QC |

## 3 box tôi không tin (ứng viên)

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---:|---|
| s02f09 | p26 | Car | 0.3965 | E1, E2, E3, E7 |
| s02f09 | p28 | Car | 0.3903 | E1, E2, E3, E7 |
| s02f09 | p30 | Car | 0.3519 | E6, score thấp |

## Kết luận

PointPillars giúp giảm công sửa nhãn theo
trọng số chi phí của bài lab, nhưng vẫn cần
một lớp kiểm định hình học độc lập.

Box p2 có score 0.9357 nhưng bị cảnh báo E7.
Không nên sử dụng confidence làm tiêu chí
duy nhất để chấp nhận nhãn.

## Hạn chế

- Thực nghiệm chỉ sử dụng một frame.
- Snapshot Day 24 chưa được xác nhận là gold.
- Cờ QC chưa đồng nghĩa với lỗi thực tế.
- Thiếu ảnh camera trong gói CVAT T1.
- Chi phí là chỉ số quy đổi, không phải
  thời gian thao tác thực tế.
- Các box tin và không tin là ứng viên,
  cần đối chiếu bằng chứng thực tế.
