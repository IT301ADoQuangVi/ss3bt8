# Phân tích Bài 8

## 1. Input / Output
- Xem lô: chọn toàn bộ hoặc k mã mới nhất. Lô rỗng: `Lô voucher đang trống.`
- Phát mã: nhập mã và giá trị. Mã hợp lệ được chuẩn hóa chữ hoa rồi thêm cuối lô; mã trùng vẫn thêm. Sai mã/giá trị: báo lỗi, lô không đổi.
- Kiểm tra trùng: chọn một trong hai cách, in mã tăng dần và số lần; không trùng in `Không có mã trùng.`. Lô không bị đổi.
- Benchmark: đo hai cách với 1.000, 2.000, 4.000 mã bằng `timeit`.
- Thoát: khóa lô và kết thúc. Menu sai hoặc k không phải số nguyên dương: in đúng thông báo theo đề.

## 2. Luồng
1. Tạo lô mẫu.
2. Lặp menu chính đến khi chọn 5.
3. Gọi menu xem / phát / kiểm tra / benchmark theo lựa chọn.
4. Bắt lỗi dữ liệu ở menu, không để chương trình dừng.

## 3. Hai cách tìm mã trùng
Lô mẫu: `A, B, A, C, B, D, A`.
- Cách 1: với mỗi mã chưa xét, duyệt cả lô để đếm. Kết quả `A:3, B:2`. Thời gian O(n²), bộ nhớ phụ O(n).
- Cách 2: chép mã sang list, sort rồi đếm các mã đứng cạnh nhau. Kết quả `A:3, B:2`. Thời gian O(n log n), bộ nhớ phụ O(n).

## 4. So sánh và chọn
| Tiêu chí | Cách 1 | Cách 2 |
|---|---|---|
| Tốc độ | O(n²), chậm khi lô lớn | O(n log n), nhanh hơn |
| Bộ nhớ phụ | O(n) | O(n) |
| Dễ đọc | Dễ hiểu | Dễ hiểu, thêm bước sort |
| Bảo trì | Ít bước | Ít bước, tách rõ đếm |
| Bối cảnh | Lô nhỏ | Lô 200.000 mã |

Số đo trên máy chạy Python 3.13, một lần đo: 1.000 mã: 23.2 / 0.13 ms; 2.000 mã: 89.2 / 0.25 ms; 4.000 mã: 363.2 / 0.50 ms (cách 1 / cách 2). Máy khác có thể khác.

Chọn cách 2 cho 200.000 mã: sort một bản sao, không sửa lô gốc; chạy nhanh hơn nhiều so với cách 1.
