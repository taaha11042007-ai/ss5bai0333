# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| **Chức năng** | **Dữ liệu nhập (kiểu)** | **Kết quả in ra khi hợp lệ** | **Thông báo trong các bẫy** |
|---|---|---|---|
| 1.1 Kiểm tra một mã | Mã vận đơn (str) | `Mã JT8402193752 hợp lệ.` | `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`; `Mã JT8402193753 sai chữ số kiểm tra.` |
| 1.2 Tính chữ số kiểm tra | 9 chữ số đầu (str) | `Mã đầy đủ: JT2604559019` | `Lỗi: 9 chữ số đầu phải gồm đúng 9 chữ số` |
| 2. Nhận đơn | Mã vận đơn (str), người nhận (str) | Thêm đơn vào danh sách và thông báo đã nhận đơn | `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`; `Lỗi: Mã vận đơn sai chữ số kiểm tra`; `Lỗi: Mã <MÃ> đã được nhận`; `Lỗi: Người nhận không được để trống` |
| 3. Kiểm tra lô mã | Các mã vận đơn cách nhau bằng dấu phẩy (str) | `Hợp lệ 2/3 mã.` | In `Mã sai: ...` nếu có mã sai; giữ thứ tự ban đầu; không in dòng mã sai nếu không có mã sai |
| 4. Xem đơn đã nhận | Không có | Hiển thị danh sách đơn đã nhận | Thông báo nếu danh sách rỗng |
| 5. Thoát | Lựa chọn menu (str) | `Tạm biệt!` | Không có |
| Menu chính | Lựa chọn từ 1 đến 5 (str) | Thực hiện chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| Menu phụ | Lựa chọn 1 hoặc 2 (str) | Kiểm tra mã hoặc tính chữ số kiểm tra | `Lựa chọn không hợp lệ.` |

### Quy tắc xử lý

- Mã vận đơn gồm tiền tố `JT` và đúng 10 chữ số.
- Chữ số cuối được tính theo thuật toán Luhn.
- Hàm `clean` loại bỏ dấu cách, dấu gạch ngang và chuyển chữ thường thành chữ hoa.
- Mã được chuẩn hóa trước khi kiểm tra định dạng và chữ số kiểm tra.
- Không được nhận mã đã tồn tại.
- Người nhận không được để trống.
- Kiểm tra lô mã phải giữ thứ tự mã sai.
- Lô rỗng được xem là có 0 mã hợp lệ trên tổng 0 mã.

## 2. Luồng chương trình

### Chương trình chính

1. Khởi tạo danh sách đơn bằng `make_parcels()`.
2. Hiển thị menu chính gồm 5 chức năng.
3. Nhập lựa chọn của người dùng.
4. Nếu chọn 1:
   - Hiển thị menu phụ.
   - Chọn 1: nhập mã, gọi `normalize()`, sau đó gọi `is_valid()`.
   - Chọn 2: nhập 9 chữ số đầu, gọi `check_digit()` để tính chữ số kiểm tra và ghép thành mã đầy đủ.
   - Nếu chọn sai, in thông báo lựa chọn không hợp lệ.
5. Nếu chọn 2:
   - Nhập mã vận đơn và người nhận.
   - Gọi `receive()` để kiểm tra và nhận đơn.
   - Nếu phát sinh lỗi, hiển thị thông báo lỗi.
6. Nếu chọn 3:
   - Nhập các mã cách nhau bằng dấu phẩy.
   - Tách chuỗi thành danh sách mã.
   - Gọi `invalid_codes()` để tìm mã sai.
   - Tính số mã hợp lệ.
   - In số lượng mã hợp lệ trên tổng số mã.
   - Nếu có mã sai thì in danh sách mã sai.
7. Nếu chọn 4:
   - Hiển thị danh sách đơn đã nhận.
8. Nếu chọn 5:
   - In thông báo tạm biệt và kết thúc chương trình.
9. Nếu nhập lựa chọn khác:
   - In thông báo lỗi menu chính.
10. Tiếp tục cho đến khi người dùng chọn thoát.

### Luồng xử lý mã vận đơn

1. Nhận chuỗi mã từ người dùng.
2. Gọi `clean()` để chuẩn hóa chuỗi.
3. Kiểm tra mã có đúng 12 ký tự, bắt đầu bằng `JT` và có 10 chữ số hay không.
4. Nếu sai định dạng, phát sinh `ValueError`.
5. Nếu đúng định dạng, gọi `is_valid()` để kiểm tra Luhn.
6. Nếu tổng Luhn chia hết cho 10, mã hợp lệ.
7. Nếu không chia hết cho 10, mã sai chữ số kiểm tra.

## 3. Ba hàm đệ quy

| **Hàm** | **Trường hợp cơ sở** | **Bước đệ quy** | **Vì sao dừng** |
|---|---|---|---|
| `clean` | Chuỗi rỗng trả về `""`. | Xử lý ký tự đầu tiên, bỏ dấu cách hoặc dấu gạch ngang, chuyển chữ thường thành chữ hoa rồi nối với `clean(text[1:])`. | Mỗi lần gọi loại bỏ một ký tự. Khi chuỗi rỗng thì kết thúc. |
| `luhn_sum` | Chuỗi chữ số rỗng trả về 0. | Lấy chữ số cuối, kiểm tra biến `double`, nếu cần thì nhân đôi và trừ 9 khi lớn hơn 9. Cộng với kết quả của lời gọi đệ quy trên phần chuỗi còn lại và đảo trạng thái `double`. | Mỗi lần gọi loại bỏ một chữ số. Khi chuỗi rỗng thì trả về 0. |
| `invalid_codes` | Danh sách rỗng trả về `[]`. | Lấy mã đầu tiên, chuẩn hóa và kiểm tra. Gọi đệ quy với danh sách còn lại. Nếu mã đầu tiên sai thì thêm vào kết quả. | Mỗi lần gọi giảm số phần tử đi một. Khi danh sách rỗng thì dừng. |

### Chạy tay `luhn_sum("8402193752", False)`

Xét các chữ số từ phải sang trái.

- Chữ số cuối cùng không gấp đôi.
- Các chữ số tiếp theo lần lượt gấp đôi ở vị trí thứ 2, 4, 6, 8, 10.
- Nếu kết quả nhân đôi lớn hơn 9 thì trừ 9.

| **Tầng** | **Chữ số** | **Gấp đôi?** | **Giá trị cộng** |
|---|---:|---|---:|
| 1 | 2 | Không | 2 |
| 2 | 5 | Có | 1 |
| 3 | 7 | Không | 7 |
| 4 | 3 | Có | 6 |
| 5 | 9 | Không | 9 |
| 6 | 1 | Có | 2 |
| 7 | 2 | Không | 2 |
| 8 | 0 | Có | 0 |
| 9 | 4 | Không | 4 |
| 10 | 8 | Có | 7 |

Tổng:

\[
2+1+7+6+9+2+2+0+4+7=40
\]

Kiểm tra:

\[
40 \bmod 10=0
\]

Vậy mã `JT8402193752` hợp lệ.

### Cách tính chữ số kiểm tra

Với 9 chữ số đầu `260455901`:

1. Gọi `luhn_sum(body, True)` để tính tổng Luhn giả định khi thêm chữ số kiểm tra ở cuối.
2. Tính chữ số kiểm tra:

\[
d=(10-(S\bmod 10))\bmod 10
\]

3. Với dữ liệu trên, chữ số kiểm tra là `9`.
4. Mã đầy đủ là `JT2604559019`.

## 4. Chi phí chép chuỗi khi cắt text[1:]

Mỗi lần gọi `text[1:]`, Python tạo một chuỗi mới chứa các ký tự còn lại.

Với chuỗi có độ dài n:

- Lần đầu tiên chép n - 1 ký tự.
- Lần thứ hai chép n - 2 ký tự.
- Các lần tiếp theo giảm dần.
- Lần cuối cùng không còn ký tự cần chép.

Tổng số ký tự phải chép:

\[
S=(n-1)+(n-2)+...+2+1+0
\]

Sử dụng công thức tổng cấp số cộng:

\[
S=\frac{n(n-1)}{2}
\]

Suy ra:

\[
S=\frac{n^2-n}{2}
\]

Độ phức tạp thời gian:

\[
\boxed{O(n^2)}
\]

Độ phức tạp không gian trong trường hợp các chuỗi con được giữ trong những tầng đệ quy đang chờ:

\[
\boxed{O(n^2)}
\]

**Kết luận:** Mặc dù mỗi tầng đệ quy chỉ xử lý một ký tự, thao tác cắt chuỗi `text[1:]` tạo ra các chuỗi mới nên tổng chi phí chép ký tự tăng theo bậc hai.
