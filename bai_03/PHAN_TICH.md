# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `check_time` | `text` (str) | Trả giờ chiếu đã bỏ khoảng trắng | Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59 |
| `find_show` | `shows` (list), `code` (str) | Trả suất chiếu tìm được | Không có suất `<mã>` |
| `add_show` | `code`, `film`, `time_text`, `seats_text` (str) | Thêm suất mới, trả mã suất viết hoa | Mã suất trống hoặc đã có, Tên phim không được để trống, lỗi giờ, lỗi số ghế |
| `sort_shows` | `shows` (list), `mode` (str) | Trả danh sách mới đã xếp và số lượt | Không thay đổi lịch gốc |
| `book` | `code`, `qty_text` (str), `shows` (list) | Trừ số ghế, trả số ghế còn lại | Số vé phải từ 1 đến 10, Suất `<mã>` chỉ còn `<k>` ghế, Không có suất `<mã>` |
| Xem suất chiếu | Lựa chọn menu phụ (str) | In danh sách theo giờ hoặc ghế trống và số lượt xếp | Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2 |
| Menu chính | Lựa chọn (str) | Thực hiện chức năng tương ứng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4 |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo danh sách suất chiếu bằng `make_shows()`
2. Hiển thị menu chính và nhập lựa chọn
3. Nếu chọn 1:
   - Hiển thị menu phụ gồm theo giờ và theo ghế trống
   - Nhập lựa chọn và gọi `sort_shows()`
   - In danh sách đã xếp và số lượt chạy
   - Nếu nhập sai thì in thông báo lỗi
4. Nếu chọn 2:
   - Nhập mã suất, tên phim, giờ chiếu, số ghế
   - Gọi `add_show()` để kiểm tra và thêm suất
5. Nếu chọn 3:
   - Nhập mã suất và số vé
   - Gọi `book()` để kiểm tra và cập nhật số ghế
6. Nếu chọn 4 thì in `Tạm biệt!` và kết thúc
7. Nếu dữ liệu sai thì in `Lỗi:` kèm thông báo và tiếp tục menu

## 3. Hàm so sánh cho hai cách xếp

- Theo giờ: a đứng trước b nếu giờ chiếu của a nhỏ hơn giờ chiếu của b, nếu cùng giờ thì mã suất tăng dần
- Theo ghế: a đứng trước b nếu số ghế trống của a lớn hơn số ghế của b, nếu cùng số ghế thì mã suất tăng dần

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

**Giải thuật**

1. Tạo bản sao danh sách để không thay đổi lịch gốc
2. Khởi tạo số lượt bằng 0
3. Duyệt từng lượt, mỗi lượt đặt `swapped = False` và tăng số lượt
4. So sánh từng cặp liền kề theo cách xếp đã chọn
5. Nếu sai thứ tự thì đổi chỗ và đặt `swapped = True`
6. Nếu hết lượt mà `swapped = False` thì dừng
7. Trả về danh sách đã xếp và số lượt

**Lưu đồ**

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Sao chép danh sách]
    B --> C[Khởi tạo số lượt = 0]
    C --> D{Còn lượt duyệt?}
    D -- Có --> E[Tăng lượt, swapped = False]
    E --> F[So sánh hai suất liền kề]
    F --> G{Sai thứ tự?}
    G -- Có --> H[Đổi chỗ, swapped = True]
    G -- Không --> I{Còn cặp cần xét?}
    H --> I
    I -- Có --> F
    I -- Không --> J{swapped = False?}
    J -- Có --> K[Trả kết quả]
    J -- Không --> D
    D -- Không --> K
    K --> L([Kết thúc])
```

**Chạy tay theo giờ**

Danh sách ban đầu: `S1, S2, S3, S4, S5`

| Lượt | Danh sách sau lượt | Cờ swapped |
|---|---|---|
| Ban đầu | S1, S2, S3, S4, S5 | - |
| 1 | S2, S3, S4, S1, S5 | True |
| 2 | S2, S4, S3, S1, S5 | True |
| 3 | S2, S4, S3, S1, S5 | False |

- Lượt 1: Đổi S1 với S2, S3 và S4
- Lượt 2: Đổi S3 với S4
- Lượt 3: Không có cặp nào cần đổi chỗ nên `swapped = False` và thuật toán dừng
- Lượt cuối vẫn phải chạy để xác nhận danh sách đã đúng thứ tự