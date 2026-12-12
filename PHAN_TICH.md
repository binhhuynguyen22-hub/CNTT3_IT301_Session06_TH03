# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng        | Dữ liệu nhập (kiểu)            | Kết quả in ra khi hợp lệ                               | Thông báo trong các bẫy                       |
| ---------------- | ------------------------------ | ------------------------------------------------------ | --------------------------------------------- |
| Xem danh sách    | orders (list)                  | In danh sách đơn thuốc                                 | Danh sách trống                               |
| Nhận đơn         | order_code (str), amount (int) | Thêm đơn thuốc vào danh sách                           | Mã đơn không hợp lệ; số lượng không hợp lệ    |
| Hủy đơn          | order_code (str)               | Chuyển trạng thái đơn từ MOI thành HUY                 | Không tìm thấy đơn phù hợp                    |
| compact          | orders (list)                  | Dồn đơn MOI về đầu danh sách; trả về copies (int)      | Danh sách rỗng hoặc không cần dồn: copies = 0 |
| drop_cancelled   | orders (list)                  | Xóa đơn HUY tại chỗ; trả về số đơn đã xóa (int)        | Không có đơn HUY: k = 0                       |
| merge_duplicates | orders (list)                  | Gộp mã đơn trùng liền nhau; trả về số đơn đã gộp (int) | Không có mã trùng: k = 0                      |
| reverse_in_place | orders (list)                  | Đảo ngược danh sách tại chỗ                            | Danh sách rỗng hoặc có 1 đơn                  |
| Menu chính       | choice (str)                   | Thực hiện chức năng tương ứng                          | Lựa chọn không hợp lệ                         |
| Menu dọn đơn     | choice (str)                   | Thực hiện chức năng tương ứng                          | Lựa chọn không hợp lệ                         |
## 2. Luồng chương trình
1. Bắt đầu chương trình, gọi make_orders() để khởi tạo danh sách đơn thuốc.
2. Hiển thị menu chính và nhận lựa chọn của người dùng.
3. Nếu chọn 1, in danh sách đơn thuốc hiện tại.
4. Nếu chọn 2, nhập mã đơn và số lượng, kiểm tra dữ liệu rồi thêm đơn mới.
5. Nếu chọn 3, nhập mã đơn, tìm các đơn phù hợp và chuyển trạng thái MOI thành HUY.
6. Nếu chọn 4, hiển thị menu dọn danh sách:
   - Chọn 1: Gọi drop_cancelled() để xóa đơn HUY.
   - Chọn 2: Gọi merge_duplicates() để gộp mã đơn trùng liền nhau.
   - Chọn 3: Gọi reverse_in_place() để đảo thứ tự danh sách.
   Sau khi thực hiện, thông báo kết quả và quay lại menu chính.
7. Nếu chọn 5, thoát chương trình.
8. Nếu nhập lựa chọn không hợp lệ, thông báo lỗi và yêu cầu nhập lại.
## 3. Chạy tay compact

## 3. Chạy tay compact

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước                                                    | Số lần gán |
| ---------- | ---------- | ------------------------------------------------------------------------ | ---------- |
| Ban đầu    | 0          | [PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006] | 0          |
| 0          | 1          | [PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006] | 0          |
| 1          | 1          | Không thay đổi                                                           | 0          |
| 2          | 2          | [PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006] | 1          |
| 3          | 3          | Không thay đổi                                                           | 1          |
| 4          | 3          | Không thay đổi                                                           | 1          |
| 5          | 4          | [PC1001, PC1003, PC1003, PC1005, PC1004, PC1005, PC1005, PC1005, PC1006] | 2          |
| 6          | 5          | [PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1005, PC1005, PC1006] | 3          |
| 7          | 6          | [PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1005, PC1005, PC1006] | 4          |
| 8          | 7          | [PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1005, PC1006, PC1006] | 5          |
## 4. remove trong vòng lặp và dồn tại chỗ

| Cách                  | Số phần tử bị dịch                                                        | Big-O |
| --------------------- | ------------------------------------------------------------------------- | ----- |
| remove trong vòng lặp | Có thể dịch nhiều lần; trường hợp xấu nhất khoảng n(n-1)/2 lần dịch       | O(n²) |
| Dồn tại chỗ           | Mỗi phần tử được duyệt một lần, chỉ ghi đè khi cần; cắt phần đuôi một lần | O(n)  |

remove() xóa một phần tử ở giữa hoặc đầu list sẽ khiến các phần tử phía sau dịch sang trái. Nếu xóa nhiều phần tử trong vòng lặp, việc dịch chuyển bị lặp lại nhiều lần.
Dồn tại chỗ sử dụng hai chỉ số read và write: read duyệt từng phần tử, write ghi các phần tử cần giữ về phía trước.
Sau khi duyệt xong, dùng del orders[write:] đúng một lần để xóa phần đuôi. Vì không dịch chuyển nhiều lần trong vòng lặp nên độ phức tạp tổng thể là O(n).