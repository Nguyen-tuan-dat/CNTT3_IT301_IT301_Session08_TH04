# Phân tích và thiết kế: lịch sử xem Galaxy Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch sử | Thứ tự `1` hoặc `2` | In danh sách theo thứ tự đã chọn và số mục | Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 2. Xem một phim | Tên phim | Thêm phim vào cuối; in `Đã ghi <tên> vào lịch sử.` | Tên rỗng hoặc dài hơn 40 ký tự: `Lỗi: Tên phim phải có từ 1 đến 40 ký tự`. Nếu vượt 6 mục, xóa phim cũ nhất và báo `Đã bỏ mục cũ nhất: <tên>.` |
| 3. Xóa mục vừa xem | Không có | Xóa phim ở cuối; in `Đã xóa <tên> khỏi lịch sử.` | Danh sách rỗng: `Lỗi: Lịch sử xem đang trống` |
| 4. Nhập mục cũ | Tên phim | Thêm phim vào đầu; in `Đã nhập <tên> vào đầu lịch sử.` | Tên không hợp lệ: `Lỗi: Tên phim phải có từ 1 đến 40 ký tự`. Đủ 6 mục: `Lỗi: Lịch sử đã đủ 6 mục, không nhập thêm mục cũ` |
| 5. Thoát | Chọn `5` | In `Hẹn gặp lại trên Galaxy Play!` và kết thúc | Nhập chữ: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; số ngoài 1–5: `Lựa chọn không hợp lệ.` |


**Quy tắc dữ liệu:** `head` luôn trỏ đến phim cũ nhất, `tail` trỏ đến
phim mới nhất. Danh sách lưu tối đa 6 node. `size` phải bằng số node
thực tế. `head.prev` và `tail.next` luôn là `None` khi danh sách không
rỗng.

## 2. Luồng chương trình

### 2.1. Luồng menu chính

1.  Khởi tạo lịch sử bằng `make_history()` (4 phim mẫu).
2.  In menu chính, nhận lựa chọn.
3.  Nếu lựa chọn là `1`, mở menu phụ:
    -   `1`: duyệt từ `tail` theo `prev`, in mới nhất trước.
    -   `2`: gọi `to_text()`, in cũ nhất trước.
    -   Lựa chọn khác: báo `Lựa chọn không hợp lệ.` rồi quay lại menu
        chính.
    -   Sau khi in danh sách, in `size` kèm chữ `mục`.
4.  Nếu lựa chọn là `2`, nhận tên phim và gọi `watch()`. Hàm này tự kiểm
    tra tên, thêm cuối danh sách và nếu vượt 6 node thì xóa đầu danh
    sách.
5.  Nếu lựa chọn là `3`, gọi `undo_last()` để xóa node `tail`.
6.  Nếu lựa chọn là `4`, nhận tên phim và gọi `import_old()` để thêm
    node vào đầu. Nếu đã đủ 6 mục thì từ chối.
7.  Nếu lựa chọn là `5`, in lời chào và kết thúc.
8.  Mọi lỗi dữ liệu nghiệp vụ được bắt tại CLI, in theo dạng
    `Lỗi: <thông báo>` rồi tiếp tục vòng lặp; không để chương trình dừng
    đột ngột.

### 2.2. Mã giả các thao tác

**Thêm đầu (`add_first(value)`)** - Tạo node mới. - Nếu danh sách rỗng:
gán cả `head` và `tail` bằng node mới. - Ngược lại: nối `node.next` với
`head`, nối `head.prev` với node, rồi cập nhật `head`. - Tăng `size`
đúng 1.

**Thêm cuối (`add_last(value)`)** - Tạo node mới. - Nếu danh sách rỗng:
gán cả `head` và `tail` bằng node mới. - Ngược lại: nối `node.prev` với
`tail`, nối `tail.next` với node, rồi cập nhật `tail`. - Tăng `size`
đúng 1.

**Xóa đầu (`remove_first()`)** - Nếu rỗng: phát sinh
`IndexError(EMPTY_MESSAGE)`. - Lưu giá trị của `head`. - Nếu chỉ có một
node: đặt `head = tail = None`. - Nếu có nhiều node: chuyển `head` sang
`head.next`, đặt `head.prev = None`. - Giảm `size` 1 và trả về giá trị
đã lưu.

**Xóa cuối (`remove_last()`)** - Nếu rỗng: phát sinh
`IndexError(EMPTY_MESSAGE)`. - Lưu giá trị của `tail`. - Nếu chỉ có một
node: đặt `head = tail = None`. - Nếu có nhiều node: chuyển `tail` sang
`tail.prev`, đặt `tail.next = None`. - Giảm `size` 1 và trả về giá trị
đã lưu.

**Xem phim (`watch`)** - Kiểm tra và chuẩn hóa tên. - Gọi `add_last`. -
Nếu `size > 6`, gọi `remove_first`. - Trả về
`(tên_mới, tên_bị_loại_bỏ_hoặc_None)`.

**Nhập phim cũ (`import_old`)** - Kiểm tra và chuẩn hóa tên trước. - Nếu
`size == 6`, phát sinh `ValueError` với thông báo giới hạn. - Gọi
`add_first` và trả về tên đã nhập.

## 3. Sơ đồ `prev`, `next`, `head`, `tail`

Quy ước: mũi tên `next` đi từ trái sang phải; mũi tên `prev` đi từ phải
sang trái. `None` là không trỏ đến node nào.

### 3.1. Xóa đầu khi có 3 node

**Trước `remove_first()`**

``` text
head                                              tail
 |                                                  |
 v                                                  v
None <-prev- [A] <-> [B] <-> [C] -next-> None
          next ->     next -> 
```

**Sau `remove_first()`** (giá trị trả về là `A`)

``` text
             head                           tail
              |                               |
              v                               v
None <-prev- [B] <-> [C] -next-> None
              next ->
```

Node `A` được tách khỏi danh sách; `B.prev = None`; `head = B`; `tail`
vẫn là `C`; `size` giảm từ 3 xuống 2.

### 3.2. Xóa cuối khi có 3 node

**Trước `remove_last()`**

``` text
head                                              tail
 |                                                  |
 v                                                  v
None <-prev- [A] <-> [B] <-> [C] -next-> None
          next ->     next ->
```

**Sau `remove_last()`** (giá trị trả về là `C`)

``` text
head                       tail
 |                           |
 v                           v
None <-prev- [A] <-> [B] -next-> None
          next ->
```

Node `C` được tách khỏi danh sách; `B.next = None`; `tail = B`; `head`
vẫn là `A`; `size` giảm từ 3 xuống 2.

### 3.3. Xóa đầu khi chỉ có 1 node

**Trước `remove_first()`**

``` text
head, tail
    |
    v
None <-prev- [A] -next-> None
```

**Sau `remove_first()`**

``` text
head = None
tail = None
size = 0
```

Node duy nhất được xóa; cả `head` và `tail` đều trở thành `None`.

### 3.4. Xóa cuối khi chỉ có 1 node

**Trước `remove_last()`**

``` text
head, tail
    |
    v
None <-prev- [A] -next-> None
```

**Sau `remove_last()`**

``` text
head = None
tail = None
size = 0
```
Kết quả giống xóa đầu: danh sách rỗng, `head = tail = None`, `size = 0`.

## 4. So sánh danh sách liên kết đơn và đôi

| Thao tác | Danh sách đơn | Danh sách đôi |
|---|---|---|
| Thêm đầu | O(1) | O(1) |
| Thêm cuối | O(n) | O(1) |
| Xóa đầu | O(1) | O(1) |
| Xóa cuối | O(n) | O(1) |
| In mới nhất trước | Không duyệt ngược trực tiếp được | O(n), duyệt từ `tail` theo `prev` |

**Bộ nhớ thêm mỗi node:**
- Danh sách đơn: 1 liên kết `next`.
- Danh sách đôi: 2 liên kết `prev` và `next`, nhiều hơn danh sách đơn 1 liên kết mỗi node.

**Kết luận:** Danh sách đôi tốn thêm bộ nhớ nhưng thêm, xóa ở hai đầu đều O(1) và có thể duyệt ngược trực tiếp.