# PHÂN TÍCH VÀ THIẾT KẾ: TỐC ĐỘ BỐC DỠ GEMADEPT

## 1. Input / Output

| Chức năng         | Dữ liệu nhập (kiểu)              | Kết quả in ra khi hợp lệ                                         | Thông báo trong các bẫy                               |
| ----------------- | -------------------------------- | ---------------------------------------------------------------- | ----------------------------------------------------- |
| 1. Xem hàng chờ   | Không                            | Danh sách mã tàu và số container                                 | `Chưa có tàu nào`                                     |
| 2. Thêm tàu       | Mã tàu (str), số container (str) | `Đã thêm <mã>`                                                   | Sai định dạng mã; mã trùng; số container không hợp lệ |
| 3. Chọn giải pháp | Lựa chọn 1 hoặc 2 (str)          | `Đang dùng giải pháp 1/2`                                        | `Giải pháp phải là 1 hoặc 2`                          |
| 4. Tìm tốc độ     | Số giờ cho phép (str)            | Thời gian từng tàu, tốc độ nhỏ nhất, tổng giờ và số lần kiểm tra | Số giờ không hợp lệ; không đủ giờ hoàn thành          |
| 5. Đo so sánh     | Không                            | Bảng thời gian và số lần kiểm tra của hai giải pháp              | Không có                                              |
| 6. Thoát          | Không                            | `Tạm biệt!`                                                      | Không có                                              |

**Quy tắc dữ liệu:**

- Mỗi tàu gồm mã tàu và số container: `(ship_code, container_count)`.
- Mã tàu có dạng `GMD` + 2 chữ số, ví dụ `GMD06`.
- Số container từ 1 đến 5000.
- Số giờ cho phép từ 1 đến 10000.
- Mỗi tàu cần `ceil(container / speed)` giờ; các tàu được bốc dỡ lần lượt.

## 2. Luồng chương trình

1. Khởi tạo hàng chờ bằng `make_ships()`.
2. Chọn giải pháp mặc định là giải pháp 2 (Binary Search).
3. Hiển thị menu gồm 6 chức năng.
4. Người dùng chọn chức năng:
   - Xem hàng chờ: duyệt và hiển thị danh sách tàu.
   - Thêm tàu: kiểm tra mã, số container và mã trùng, sau đó thêm vào cuối danh sách.
   - Chọn giải pháp: chọn thử lần lượt hoặc tìm nhị phân.
   - Tìm tốc độ: nhập số giờ, kiểm tra tính hợp lệ, chạy thuật toán và hiển thị kết quả.
   - Đo so sánh: chạy benchmark cho hai giải pháp.
   - Thoát: kết thúc chương trình.
5. Nếu dữ liệu không hợp lệ, hiển thị thông báo lỗi và quay lại menu.
6. Lặp lại cho đến khi người dùng chọn thoát.

## 3. Hai giải pháp: ý tưởng, tính đơn điệu, mã giả

### 3.1. Giải pháp 1 – Thử lần lượt

**Ý tưởng:** Thử tốc độ từ 1 container/giờ, tăng dần từng đơn vị. Tại mỗi tốc độ, tính tổng số giờ cần thiết. Khi tổng giờ nhỏ hơn hoặc bằng số giờ cho phép, tốc độ hiện tại chính là tốc độ nhỏ nhất.

**Mã giả:**

```text
speed = 1
checks = 0

Lặp vô hạn:
    total = hours_needed(ships, speed)
    checks = checks + 1

    Nếu total <= hours:
        Trả về (speed, checks)

    speed = speed + 1
```

**Độ phức tạp:** O(M × C), với M là số tàu, C là số container lớn nhất.

### 3.2. Giải pháp 2 – Tìm kiếm nhị phân

**Ý tưởng:** Tìm tốc độ nhỏ nhất trong đoạn `[1, max_container_count]`. Nếu tốc độ giữa đã đáp ứng thời gian, tiếp tục tìm bên trái để giảm tốc độ. Nếu chưa đáp ứng, tìm bên phải để tăng tốc độ.

**Mã giả:**

```text
low = 1
high = container lớn nhất
best = high
checks = 0

Trong khi low <= high:
    mid = (low + high) // 2
    total = hours_needed(ships, mid)
    checks = checks + 1

    Nếu total <= hours:
        best = mid
        high = mid - 1
    Ngược lại:
        low = mid + 1

Trả về (best, checks)
```

**Tính đơn điệu:**

- Tốc độ càng lớn thì thời gian bốc dỡ của mỗi tàu càng giảm hoặc giữ nguyên.
- Nếu tốc độ `s` đáp ứng yêu cầu thì mọi tốc độ lớn hơn `s` cũng đáp ứng.
- Nếu tốc độ `s` không đáp ứng thì mọi tốc độ nhỏ hơn `s` cũng không đáp ứng.

Vì vậy, bài toán có tính đơn điệu và phù hợp với Binary Search trên đáp án.

**Độ phức tạp:** O(M × log C).

## 4. Giải pháp 2: bất biến, chạy tay 20 giờ

### 4.1. Bất biến tìm kiếm

Trong quá trình tìm kiếm:

- Các tốc độ nhỏ hơn `low` đã được xác định là không đáp ứng.
- Các tốc độ lớn hơn hoặc bằng `high + 1` đã được xác định là đáp ứng.
- `best` lưu tốc độ đáp ứng nhỏ nhất đã tìm thấy.
- Khi kết thúc, `low > high`, `best` chính là tốc độ nhỏ nhất thỏa mãn yêu cầu.

### 4.2. Chạy tay với 20 giờ

Dữ liệu ban đầu:

| Mã tàu | Số container |
| ------ | -----------: |
| GMD01  |          340 |
| GMD02  |          125 |
| GMD03  |          610 |
| GMD04  |           90 |
| GMD05  |          455 |

Số giờ cho phép: **20 giờ**.

Công thức:

\[
H(s)=\sum\_{i=1}^{n}\left\lceil\frac{c_i}{s}\right\rceil
\]

Bảng chạy Binary Search:

| Lần | low | high | mid | Tổng giờ | Kết quả             |
| --: | --: | ---: | --: | -------: | ------------------- |
|   1 |   1 |  610 | 305 |        8 | Đạt, tìm trái       |
|   2 |   1 |  304 | 152 |       13 | Đạt, tìm trái       |
|   3 |   1 |  151 |  76 |       24 | Không đạt, tìm phải |
|   4 |  77 |  151 | 114 |       16 | Đạt, tìm trái       |
|   5 |  77 |  113 |  95 |       19 | Đạt, tìm trái       |
|   6 |  77 |   94 |  85 |       22 | Không đạt, tìm phải |
|   7 |  86 |   94 |  90 |       20 | Đạt, tìm trái       |
|   8 |  86 |   89 |  87 |       22 | Không đạt, tìm phải |
|   9 |  88 |   89 |  88 |       21 | Không đạt, tìm phải |
|  10 |  89 |   89 |  89 |       21 | Không đạt, tìm phải |

Kết thúc: `low = 90`, `high = 89`.

**Kết quả:** Tốc độ nhỏ nhất là **90 container/giờ**, tổng thời gian đúng 20 giờ.

Thời gian từng tàu:

| Mã tàu   | Container | Số giờ |
| -------- | --------: | -----: |
| GMD01    |       340 |      4 |
| GMD02    |       125 |      2 |
| GMD03    |       610 |      7 |
| GMD04    |        90 |      1 |
| GMD05    |       455 |      6 |
| **Tổng** |  **1620** | **20** |

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí        | Giải pháp 1 – Thử lần lượt | Giải pháp 2 – Binary Search               |
| --------------- | -------------------------- | ----------------------------------------- |
| Ý tưởng         | Thử từng tốc độ tăng dần   | Chia đôi khoảng tìm kiếm                  |
| Độ phức tạp     | O(M × C)                   | O(M × log C)                              |
| Số lần kiểm tra | Có thể rất lớn             | Ít hơn, tối đa khoảng 13 lần khi C ≤ 5000 |
| Tốc độ thực thi | Chậm hơn khi C lớn         | Nhanh hơn khi C lớn                       |
| Bộ nhớ phụ      | O(1)                       | O(1)                                      |

**Kết quả chạy tay với 20 giờ:**

- Giải pháp 1: 90 lần kiểm tra.
- Giải pháp 2: 10 lần kiểm tra.
- Cả hai đều cho kết quả 90 container/giờ.

**Phiên bản Python, máy đo:** Python 3.14.7, Windows 11, ASUS VivoBook X512FL, RAM 16 GB.

**Bảng benchmark trên máy thực tế:**

| Số tàu | Giải pháp 1 (ms) | Giải pháp 2 (ms) | Kiểm tra 1 | Kiểm tra 2 |
| -----: | ---------------: | ---------------: | ---------: | ---------: |
|    100 |       Điền số đo |       Điền số đo | Điền số đo | Điền số đo |
|    200 |       Điền số đo |       Điền số đo | Điền số đo | Điền số đo |
|    400 |       Điền số đo |       Điền số đo | Điền số đo | Điền số đo |

_Lưu ý: Số liệu benchmark phải lấy từ kết quả chạy chương trình thực tế, không tự đặt số liệu._

## 6. Lựa chọn

**Chọn giải pháp 2 – Binary Search** làm giải pháp mặc định.

Lý do:

- Cả hai giải pháp đều tìm được tốc độ nhỏ nhất chính xác.
- Binary Search giảm đáng kể số lần gọi `hours_needed`.
- Hiệu quả hơn khi số tàu hoặc số container lớn.
- Phù hợp với giới hạn tốc độ tối đa 5000 container/giờ.

Giải pháp 1 vẫn được giữ lại để đối chiếu kết quả và minh họa cách giải quyết bài toán bằng thử lần lượt.

**Kết luận:** Binary Search là lựa chọn tối ưu hơn về hiệu năng, trong khi giải pháp thử lần lượt dễ hiểu và phù hợp để kiểm chứng tính chính xác của thuật toán.
