# Phân tích và thiết kế: hàng chờ phát nhạc Zing MP3

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title)` | `code`: str, `title`: str | `"Đã thêm: ZM001 - Bình minh trên phố"` | Mã trùng: `"Bài ZM001 đã có trong hàng chờ."` |
| `play_next()` | Không có | `"Đang phát: ZM001 - Bình minh trên phố"` | Hàng chờ rỗng: `"Hàng chờ đang trống, không có bài để phát."` |
| `remove_song(code)` | `code`: str | `"Đã bỏ: ZM003 - Đường về nhà"` | Không tìm thấy: `"Không tìm thấy bài ZM999 trong hàng chờ."` |
| `to_lines()` | Không có | List các chuỗi được đánh số theo thứ tự phát | Hàng chờ rỗng: `["Hàng chờ đang trống."]` |

**Quy tắc xử lý dữ liệu:**
- Mã bài: xóa khoảng trắng hai đầu và chuyển thành chữ hoa bằng `strip().upper()`.
- Tên bài: xóa khoảng trắng hai đầu bằng `strip()`.
- Mã bài phải duy nhất trong hàng chờ.
- Sau mỗi thao tác, cập nhật đúng `head`, `tail`, `size` và tập mã bài `_codes`.

## 2. Giải pháp cho remove_song

Sử dụng hai biến để duyệt danh sách liên kết đơn:

- `current`: node hiện tại đang kiểm tra.
- `previous`: node đứng ngay trước `current`.

Khi tìm thấy bài cần xóa, có ba trường hợp:

### Trường hợp 1: Bỏ bài đầu

Trước khi xóa:

```text
head
 |
 v
[A] ---> [B] ---> [C] ---> None
```

Sau khi xóa A:

```text
head
 |
 v
[B] ---> [C] ---> None
```

Liên kết cần sửa:
- Cập nhật `head = current.next`.
- `tail` không thay đổi.
- Nếu danh sách chỉ có một node thì cập nhật cả `head` và `tail` thành `None`.

### Trường hợp 2: Bỏ bài giữa

Trước khi xóa:

```text
head
 |
 v
[A] ---> [B] ---> [C] ---> None
          ^
        Xóa
```

Sau khi xóa B:

```text
head
 |
 v
[A] ----------> [C] ---> None
```

Liên kết cần sửa:
- Cập nhật `previous.next = current.next`.
- `head` và `tail` không thay đổi.

### Trường hợp 3: Bỏ bài cuối

Trước khi xóa:

```text
head                    tail
 |                       |
 v                       v
[A] ---> [B] ---> [C] ---> None
                  ^
                Xóa
```

Sau khi xóa C:

```text
head           tail
 |              |
 v              v
[A] ---> [B] ---> None
```

Liên kết cần sửa:
- Cập nhật `previous.next = None`.
- Cập nhật `tail = previous`.

**Lưu ý:** Đây là trường hợp quan trọng vì nếu không cập nhật `tail`, khi thêm bài mới, node mới có thể bị nối vào node đã bị xóa.

## 3. Mã giả

### add_song

1. Chuẩn hóa mã bài bằng cách xóa khoảng trắng và chuyển thành chữ hoa.
2. Xóa khoảng trắng hai đầu của tên bài.
3. Kiểm tra mã bài có trong tập `_codes` hay chưa.
4. Nếu đã tồn tại, trả về thông báo mã bài bị trùng.
5. Tạo chuỗi bài hát theo định dạng `MÃ_BÀI - TÊN_BÀI`.
6. Tạo node mới chứa chuỗi bài hát.
7. Nếu hàng chờ rỗng:
   - Gán `head` và `tail` cùng trỏ đến node mới.
8. Nếu hàng chờ không rỗng:
   - Nối `tail.next` với node mới.
   - Cập nhật `tail` thành node mới.
9. Thêm mã bài vào `_codes`.
10. Tăng `size` lên 1.
11. Trả về thông báo thêm bài thành công.

### remove_song

1. Chuẩn hóa mã bài cần xóa.
2. Khởi tạo `previous = None`, `current = head`.
3. Duyệt danh sách cho đến khi tìm thấy mã bài hoặc hết danh sách.
4. Nếu không tìm thấy:
   - Trả về thông báo không tìm thấy bài.
5. Nếu tìm thấy:
   - Nếu `current` là node đầu, cập nhật `head = current.next`.
   - Nếu không phải node đầu, cập nhật `previous.next = current.next`.
6. Nếu `current` là node cuối, cập nhật `tail = previous`.
7. Nếu danh sách sau khi xóa rỗng, cập nhật cả `head` và `tail` thành `None`.
8. Xóa mã bài khỏi `_codes`.
9. Giảm `size` đi 1.
10. Trả về thông báo xóa bài thành công.

## 4. Big-O thời gian (n là số bài đang chờ)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | O(1) trung bình | Kiểm tra mã trùng bằng set O(1) trung bình, thêm node cuối thông qua `tail` O(1). |
| `play_next` | O(1) | Lấy node đầu thông qua `head`, cập nhật `head` và `size` trực tiếp. |
| `remove_song` | O(n) | Phải duyệt danh sách để tìm node cần xóa. |
| `to_lines` | O(n) | Phải duyệt toàn bộ danh sách để tạo các dòng hiển thị. |

