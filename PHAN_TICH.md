# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `(["KH01", "KH01"], 2)` | `["KH01"]` | `[]` | Sai | `["KH01"]` / `["KH01"]` (Đúng) |
| 2 | `(["KH01", "kh01 ", " kh01"], 2)` | `["KH01"]` | `[]` | Sai | `["KH01"]` / `["KH01"]` (Đúng) |
| 3 | `(["kh02 ", "kh02 ", "kh02 "], 2)` | `["KH02"]` | `["kh02 "]` | Sai | `["KH02"]` / `["KH02"]` (Đúng) |
| 4 | `(["KH09", "KH09", "KH02", "KH02"], 1)` | `["KH02", "KH09"]` | `["KH09", "KH02"]` | Sai | `["KH02", "KH09"]` / `["KH02", "KH09"]` (Đúng) |
| 5 | `(["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2)` | `["KH01", "KH03"]` | `[]` | Sai | `["KH01", "KH03"]` / `["KH01", "KH03"]` (Đúng) |
| 6 | `([" kh09", "KH02", "KH09 ", "kh02"], 2)` | `["KH02", "KH09"]` | `[]` | Sai | `["KH02", "KH09"]` / `["KH02", "KH09"]` (Đúng) |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | Bộ 1: `(["KH01", "KH01"], 2)` | Dòng 10: `if buyers.count(b) > min_orders and b not in result:` | Dùng phép so sánh `>` thay vì `>=`, làm bỏ sót toàn bộ khách có đúng `min_orders` đơn. |
| 2 | Bộ 2: `(["KH01", "kh01 ", " kh01"], 2)` và Bộ 3: `(["kh02 ", "kh02 ", "kh02 "], 2)` | Dòng 9–11: `for b in buyers:`, `buyers.count(b)`, `result.append(b)` | Không chuẩn hóa mã khách (`.strip().upper()`) trước khi đếm và lưu, nên cùng một khách bị đếm rời rạc theo từng cách viết và kết quả trả về vẫn giữ chữ thường/khoảng trắng dư. |
| 3 | Bộ 4: `(["KH09", "KH09", "KH02", "KH02"], 1)` | Dòng 11–12: `result.append(b)` và `return result` | Lưu mã khách theo thứ tự đơn đầu tiên xuất hiện và trả về trực tiếp mà không sắp xếp tăng dần (`sort()`). |

### Chạy tay lỗi 1

Bộ dữ liệu nhỏ nhất làm lộ lỗi 1: `buyers = ["KH01", "KH01"]`, `min_orders = 2`.
Kết quả đúng: `["KH01"]`.

| Lần lặp | `b` | `buyers.count(b)` | `count > 2`? | `b not in result` | `result` sau bước |
|---|---|---|---|---|---|
| 1 | `"KH01"` | 2 | `2 > 2` → Sai | (không xét do ngắn mạch) | `[]` |
| 2 | `"KH01"` | 2 | `2 > 2` → Sai | (không xét do ngắn mạch) | `[]` |

Kết thúc vòng lặp, hàm trả về `[]`, sai so với `["KH01"]`.

### Chạy tay lỗi 2

Bộ dữ liệu nhỏ nhất làm lộ lỗi 2 (phân tách lượt đếm do khác định dạng): `buyers = ["KH01", "kh01 ", " kh01"]`, `min_orders = 2`.
Kết quả đúng: `["KH01"]`.

| Lần lặp | `b` | `buyers.count(b)` | `count > 2`? | `b not in result` | `result` sau bước |
|---|---|---|---|---|---|
| 1 | `"KH01"` | 1 | `1 > 2` → Sai | (không xét) | `[]` |
| 2 | `"kh01 "` | 1 | `1 > 2` → Sai | (không xét) | `[]` |
| 3 | `" kh01"` | 1 | `1 > 2` → Sai | (không xét) | `[]` |

Kết thúc vòng lặp, hàm trả về `[]` thay vì `["KH01"]`. (Ngoài ra, với Bộ 3 `["kh02 ", "kh02 ", "kh02 "]`, `min_orders = 2`, hàm trả về `["kh02 "]` chưa được chuẩn hóa thành `["KH02"]`.)

### Chạy tay lỗi 3

Bộ dữ liệu nhỏ nhất làm lộ riêng lỗi 3 (tách biệt khỏi lỗi `>`): `buyers = ["KH09", "KH09", "KH02", "KH02"]`, `min_orders = 1`.
Kết quả đúng: `["KH02", "KH09"]`.

| Lần lặp | `b` | `buyers.count(b)` | `count > 1`? | `b not in result` | `result` sau bước |
|---|---|---|---|---|---|
| 1 | `"KH09"` | 2 | `2 > 1` → Đúng | Đúng (`"KH09"` chưa có) | `["KH09"]` |
| 2 | `"KH09"` | 2 | `2 > 1` → Đúng | Sai (`"KH09"` đã có) | `["KH09"]` |
| 3 | `"KH02"` | 2 | `2 > 1` → Đúng | Đúng (`"KH02"` chưa có) | `["KH09", "KH02"]` |
| 4 | `"KH02"` | 2 | `2 > 1` → Đúng | Sai (`"KH02"` đã có) | `["KH09", "KH02"]` |

Kết thúc vòng lặp, hàm trả về `["KH09", "KH02"]` thay vì `["KH02", "KH09"]`.

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của `count()` với `n` đơn của `n` khách khác nhau:
- Vòng lặp `for b in buyers` chạy `n` lần.
- Mỗi lần gọi `buyers.count(b)`, Python phải duyệt tuần tự toàn bộ `n` phần tử của `buyers` để đếm, thực hiện `n` phép so sánh.
- Tổng số lần so sánh của `count()` là: `n × n = n²`.

Số lần so sánh của `in result`:
- Với `n` khách khác nhau, mỗi khách có 1 đơn. Nếu `min_orders >= 1`, điều kiện `buyers.count(b) > min_orders` (`1 > min_orders`) luôn sai nên nhờ đánh giá ngắn mạch (`and`), biểu thức `b not in result` thực hiện `0` lần so sánh.
- Trong trường hợp xấu nhất khi toàn bộ `n` khách đều đủ ngưỡng (ví dụ `min_orders = 0` với điều kiện `1 > 0` đúng ở mọi bước), danh sách `result` có độ dài tăng dần `0, 1, 2, ..., n - 1` và mỗi lần kiểm tra `b not in result` phải so sánh hết các phần tử đã có: `0 + 1 + 2 + ... + (n - 1) = n(n - 1) / 2` lần so sánh (cũng là `O(n²)`).

Big-O thời gian: `O(n²)` ; bộ nhớ phụ: `O(n)` (vì `result` có thể chứa tối đa `k <= n` mã khách, không phải `O(1)`).

Thời gian đo với 50.000 đơn (25.000 khách, mỗi khách 2 đơn):
- Mã AI gốc (`min_orders = 2`, `len(result) = 0`): **22.25 giây** (Python 3.13.13, Windows 11, CPU 12th Gen Intel(R) Core(TM) i5-12450H).
- Mã AI sau khi sửa nhưng vẫn giữ `count()` (`min_orders = 2`, `len(result) = 25.000`): **28.20 giây** (chậm hơn nữa vì khi `>= 2` đúng, `b not in result` cũng phải quét danh sách `result` tăng dần tới 25.000 phần tử).

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Sửa | Trong hàm 1, đổi sang duyệt danh sách mới đã chuẩn hóa (`[b.strip().upper() for b in buyers]`) để không sửa list đầu vào và gộp đúng các biến thể chữ thường/khoảng trắng. Trong hàm 2, thay bằng sắp xếp rồi duyệt một lượt đếm nhóm liên tiếp. |
| `buyers.count(b) > min_orders` | Sửa (hàm 1) / Loại bỏ (hàm 2) | Đổi `>` thành `>=` để không sót khách có đúng `min_orders` đơn và đếm trên danh sách đã chuẩn hóa ở hàm 1. Ở hàm 2, loại bỏ hoàn toàn `count()` vì gọi `count()` trong vòng lặp gây độ phức tạp `O(n²)`. |
| `b not in result` và `append` | Giữ (hàm 1) / Loại bỏ phần kiểm tra trùng (hàm 2) | Hàm 1 giữ `b not in result` để tránh trùng lặp khi vẫn dùng `count()`. Hàm 2 loại bỏ `b not in result` (vốn tốn `O(k)`) vì sau khi sắp xếp, mỗi mã khách chỉ tạo thành đúng một đoạn liên tiếp nên chỉ cần `append` một lần khi kết thúc đoạn. |
| Giá trị trả về `result` | Sửa | Hàm 1 bổ sung `result.sort()` trước khi `return result` để đảm bảo thứ tự tăng dần theo mã. Hàm 2 giữ `return result` (đã tự động tăng dần nhờ sắp xếp đầu vào chuẩn hóa). |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Sai thực tế hoàn toàn (`count()` và `in result` tạo thành `O(n²)`, còn `result` dùng tới `O(n)` bộ nhớ phụ). |

## 5. Giải pháp thứ hai

Ý tưởng:
Tạo một danh sách mới `normalized` gồm các mã khách đã chuẩn hóa (`b.strip().upper()`), nhờ đó không làm thay đổi danh sách `buyers` ban đầu và không dùng `set`, `dict` hay `collections`. Tiếp theo, sắp xếp `normalized` tăng dần (`normalized.sort()`, chi phí `O(n log n)`). Khi danh sách đã có thứ tự, mọi đơn hàng của cùng một khách sẽ đứng liền kề nhau; ta chỉ cần duyệt một lượt từ đầu đến cuối để đếm độ dài từng nhóm liên tiếp và thêm mã đó vào `result` nếu `count >= min_orders`. Kết quả thu được tự động đã xếp tăng dần theo mã và không bị trùng.

Mã giả:

```text
Hàm loyal_customers_fast(buyers, min_orders):
    Nếu buyers rỗng:
        Trả về []
    normalized <- danh sách [b.strip().upper() với mỗi b trong buyers]
    Sắp xếp normalized tăng dần

    result <- []
    current <- normalized[0]
    count <- 1
    Với i từ 1 đến độ dài(normalized) - 1:
        Nếu normalized[i] == current:
            count <- count + 1
        Ngược lại:
            Nếu count >= min_orders:
                Thêm current vào result
            current <- normalized[i]
            count <- 1
    Nếu count >= min_orders:
        Thêm current vào result
    Trả về result
```

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | `O(n²)` | `O(n log n)` |
| Bộ nhớ phụ (Big-O) | `O(n)` | `O(n)` |
| Thời gian đo với 50.000 đơn | `28.20 giây` | `0.0059 giây` |
| Dễ đọc | Ngắn gọn nhưng dễ gây hiểu lầm về hiệu năng do ẩn vòng lặp trong `count()` và `in`. | Rõ ràng, mạch lạc, thể hiện tường minh từng bước chuẩn hóa – sắp xếp – gom nhóm đếm. |
| Phù hợp với 100 đơn / 50.000 đơn | Phù hợp với 100 đơn; không phù hợp với 50.000 đơn (mất gần 30 giây). | Phù hợp cho cả 100 đơn lẫn 50.000 đơn (chạy trong vài mili-giây). |

Giải pháp chọn cho báo cáo quý và lý do:
Chọn **giải pháp thứ hai (`loyal_customers_fast`)**. Cả hai hàm đều cho kết quả chính xác giống nhau trên mọi bộ kiểm thử, đều giữ nguyên danh sách `buyers` đầu vào và không dùng `set`/`dict`/`collections`, nhưng giải pháp thứ hai có độ phức tạp `O(n log n)`, chạy 50.000 đơn chỉ mất **0.0059 giây** (nhanh hơn khoảng 4.780 lần so với **28.20 giây** của cách dùng `count()`), đảm bảo báo cáo quý cho gian hàng lớn chạy tức thì và an toàn khi lượng đơn tiếp tục tăng.
