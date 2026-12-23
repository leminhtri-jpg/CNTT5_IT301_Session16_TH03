# Phân tích và thiết kế: lịch suất chiếu Galaxy

**IT301 · Session 16 · Bài thực hành 03**

Mỗi suất là một list gồm `[mã suất, tên phim, giờ chiếu, số ghế trống]`. Ví dụ, `["S1", "Mắt Biếc 2", "19:30", 42]` biểu diễn một suất lúc 19 giờ 30 còn 42 ghế. Lịch gốc lưu các suất theo thứ tự nhập. Khi khách mở màn hình xem lịch, chương trình sắp xếp trên bản sao. Khi nhân viên bán vé, chương trình cập nhật số ghế của suất trong lịch gốc.

## 1. Input / Output

Dữ liệu nhập từ bàn phím có kiểu `str`. Các hàm nghiệp vụ kiểm tra dữ liệu rồi trả kết quả hoặc báo `ValueError`. Phần menu in thông báo ra màn hình.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem theo giờ | Chọn `"1"` ở menu phụ | Các suất từ sớm đến muộn, kèm số lượt xếp | Cùng giờ thì mã nhỏ hơn đứng trước. Suất còn 0 ghế hiện `Hết vé`. |
| 1. Xem theo ghế | Chọn `"2"` ở menu phụ | Các suất từ nhiều ghế trống đến ít ghế trống, kèm số lượt xếp | Cùng số ghế thì mã nhỏ hơn đứng trước. Với 42 ghế, S1 đứng trước S5. |
| 2. Thêm suất | Mã, tên phim, giờ, số ghế đều là `str`. Số ghế được đổi sang `int` trong đoạn 0–200. | `Đã thêm suất S6`. Suất mới nằm ở cuối lịch gốc. | Từ chối mã trống hoặc trùng, tên trống, giờ sai hoặc số ghế sai. Không thêm bản ghi dở dang. |
| 3. Đặt vé | Mã suất và số vé là `str`. Số vé được đổi sang `int` trong đoạn 1–10. | Ví dụ đặt 5 vé cho S3 sẽ in `Đặt vé thành công. Còn 0 ghế`. | Mã không có, số vé sai hoặc không đủ ghế đều giữ nguyên số ghế cũ. |
| 4. Thoát | Chọn `"4"` ở menu chính | `Tạm biệt!` rồi kết thúc | Lựa chọn ngoài 1–4 sẽ được báo lỗi và chương trình hiện lại menu. |

Ví dụ hai dòng hiển thị của chức năng xem lịch theo giờ

```text
S2 | 09:15 | Lật Mặt 8 | 120 ghế trống
S4 | 10:45 | Hoạt hình Tí Hon | Hết vé
```

### Các trường hợp nhập sai

Mỗi ví dụ dưới đây bắt đầu từ lịch mẫu, trừ trường hợp ghi rõ đã đặt vé. Mã suất được bỏ khoảng trắng hai đầu và chuyển thành chữ hoa.

| Dữ liệu thử | Thông báo trên màn hình |
|---|---|
| Thêm mã `" s1 "` khi S1 đã tồn tại | `Lỗi: Mã suất trống hoặc đã có: S1` |
| Thêm mã chỉ có khoảng trắng | `Lỗi: Mã suất trống hoặc đã có:`, phần mã phía sau để trống |
| Nhập tên phim toàn dấu cách | `Lỗi: Tên phim không được để trống` |
| Nhập `07:59`, `24:00`, `9:15`, `09:60`, `09-15` hoặc `ab:cd` | `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59` |
| Nhập số ghế `-1`, `201` hoặc `2.5` | `Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| Đặt `0`, `11` hoặc `x` vé cho S1 | `Lỗi: Số vé phải từ 1 đến 10` |
| Đặt 6 vé cho S3 đang còn 5 ghế | `Lỗi: Suất S3 chỉ còn 5 ghế` |
| Đặt thêm 1 vé cho S3 sau khi đã bán hết 5 ghế | `Lỗi: Suất S3 chỉ còn 0 ghế` |
| Đặt 1 vé cho `s9` | `Lỗi: Không có suất S9` |
| Chọn `3` ở menu phụ | `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` |
| Chọn `x` ở menu chính | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

1. Gọi `make_shows()` một lần trước vòng lặp để tạo lịch ban đầu. Nếu gọi lại sau mỗi lượt, các suất mới và số vé đã bán sẽ bị mất.
2. In menu chính và đọc lựa chọn dưới dạng chuỗi. Nhập chữ hoặc để trống sẽ đi vào nhánh lựa chọn không hợp lệ.
3. **Chọn 1.** In menu phụ. Phím 1 tương ứng với `"gio"`, phím 2 tương ứng với `"ghe"`. Nếu nhập sai, in thông báo và quay lại menu chính. Nếu hợp lệ, lấy `rows, passes` từ `sort_shows`, in từng dòng rồi in `(xếp xong sau <k> lượt)`.
4. **Chọn 2.** Nhập mã, tên phim, giờ và số ghế. Kiểm tra lần lượt bốn trường này. Chỉ khi tất cả hợp lệ mới thêm suất vào cuối danh sách và trả mã đã chuẩn hóa. Các mốc `08:00`, `23:59`, 0 và 200 ghế đều được chấp nhận.
5. **Chọn 3.** Nhập mã và số vé. `find_show` tìm đúng dòng của lịch gốc. Kiểm tra số vé từ 1 đến 10, sau đó so với số ghế còn lại. Nếu đủ ghế, trừ đúng số vé rồi trả về số ghế còn lại.
6. **Chọn 4.** In lời chào và thoát vòng lặp. Với lựa chọn khác, báo lỗi menu chính.
7. Sau mỗi thao tác chưa thoát, quay lại bước 2. Khi xử lý gặp `ValueError`, menu in tiền tố `Lỗi: ` cùng thông báo rồi tiếp tục.

Sau khi bán vé, lần xem tiếp theo dùng số ghế mới nhất. Ví dụ S1 và S5 cùng còn 42 ghế nên S1 đứng trước. Nếu bán 1 vé của S1, S5 còn 42 ghế sẽ đứng trước S1 còn 41 ghế ở chế độ xếp theo ghế. Trong lịch gốc S1 vẫn là dòng đầu tiên.

## 3. Hàm so sánh cho hai cách xếp

Ký hiệu `a[0]` là mã suất, `a[2]` là giờ và `a[3]` là số ghế trống của suất a. Hàm `_comes_before(a, b, mode)` trả về `True` nếu a cần đứng trước b.

| Chế độ | Khi khóa chính khác nhau | Khi khóa chính bằng nhau |
|---|---|---|
| `gio` | a đứng trước nếu `a[2] < b[2]` | So sánh mã tăng dần |
| `ghe` | a đứng trước nếu `a[3] > b[3]` | So sánh mã tăng dần |

Mọi giờ hợp lệ đều có đúng hai chữ số giờ và hai chữ số phút. Do đó so sánh chuỗi `"09:15" < "10:45"` cho đúng thứ tự thời gian. Mã được so sánh dưới dạng chuỗi đã bỏ khoảng trắng hai đầu và viết hoa.

```text
HÀM đứng_trước(a, b, chế_độ)
    NẾU chế_độ là "gio" VÀ giờ(a) khác giờ(b)
        TRẢ VỀ giờ(a) < giờ(b)
    NẾU chế_độ là "ghe" VÀ ghế(a) khác ghế(b)
        TRẢ VỀ ghế(a) > ghế(b)
    TRẢ VỀ mã_chuẩn(a) < mã_chuẩn(b)
```

Khi xét hai ô liền kề, chương trình gọi `_comes_before(rows[j + 1], rows[j], mode)`. Nếu suất bên phải cần đứng trước suất bên trái thì đổi chỗ. Hai suất có cùng khóa chính vẫn được xét theo mã.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

### 4.1. Giải thuật

1. **B1.** Sao chép từng dòng vào list `rows`. Đặt `passes = 0` và lấy `end = n - 1` làm chỉ số cuối phần chưa xếp.
2. **B2.** Nếu `end <= 0`, trả bản sao và số lượt. Bảng có 0 hoặc 1 suất không có cặp nào cần xét.
3. **B3.** Đặt lại `swapped = False` ở đầu từng lượt.
4. **B4.** Duyệt `j` từ 0 đến `end - 1`. So sánh hai ô `j` và `j + 1`. Nếu cần đổi chỗ thì hoán đổi hai dòng và đặt `swapped = True`.
5. **B5.** Khi đã xét hết các cặp của lượt, tăng `passes` thêm 1. Nếu cờ vẫn là `False` thì trả kết quả ngay.
6. **B6.** Sau một lượt, suất ở vị trí `end` đã đúng chỗ. Giảm `end` một đơn vị rồi quay lại B2.

### 4.2. Lưu đồ

```mermaid
flowchart TD
    Start(["Bắt đầu"]) --> Init["Sao chép lịch, số lượt bằng 0, end bằng n trừ 1"]
    Init --> More{"end lớn hơn 0?"}
    More -->|Không| Done(["Trả lịch đã xếp và số lượt"])
    More -->|Có| Reset["Đặt swapped = False và j = 0"]
    Reset --> Pair{"j nhỏ hơn end?"}
    Pair -->|Có| Compare{"Suất bên phải cần đứng trước?"}
    Compare -->|Có| Swap["Đổi hai suất và đặt swapped = True"]
    Compare -->|Không| Next["Tăng j lên 1"]
    Swap --> Next
    Next --> Pair
    Pair -->|Không| Count["Tăng số lượt lên 1"]
    Count --> Flag{"Lượt này có đổi chỗ?"}
    Flag -->|Không| Done
    Flag -->|Có| Shrink["Giảm end đi 1"]
    Shrink --> More
```

### 4.3. Chạy tay theo giờ chiếu

| Mã suất | S1 | S2 | S3 | S4 | S5 |
|---|---|---|---|---|---|
| Giờ | 19:30 | 09:15 | 14:00 | 10:45 | 21:50 |

Bắt đầu từ `[S1, S2, S3, S4, S5]`. Mỗi lượt mới đều hạ cờ về `False`.

| Lượt | Các cặp đổi chỗ theo thứ tự | Danh sách sau lượt | So sánh | Đổi chỗ | Cờ cuối lượt |
|---|---|---|---:|---:|---|
| 1 | S1 với S2, S1 với S3, S1 với S4 | `[S2, S3, S4, S1, S5]` | 4 | 3 | `True` |
| 2 | S3 với S4 | `[S2, S4, S3, S1, S5]` | 3 | 1 | `True` |
| 3 | Không có | `[S2, S4, S3, S1, S5]` | 2 | 0 | `False` |

**Vì sao vẫn phải chạy lượt 3?** Sau lượt 2, người đọc đã thấy lịch đúng thứ tự, nhưng cờ vẫn là `True` do S3 và S4 vừa đổi chỗ. Chương trình cần kiểm tra lại hai cặp S2–S4 và S4–S3. Cả hai cặp đều đúng, cờ giữ nguyên `False` nên dừng. Phải tăng bộ đếm trước khi kiểm tra cờ để ghi nhận lượt xác nhận này.

Kết quả là 3 lượt, 9 lần so sánh cặp và 4 lần đổi chỗ. Thứ tự giờ cuối cùng là 09:15, 10:45, 14:00, 19:30, 21:50.

### 4.4. Đối chiếu các trường hợp biên

| Dữ liệu | Kết quả đã kiểm tra |
|---|---|
| Lịch mẫu, xếp theo số ghế | `[S2, S1, S5, S3, S4]` sau 3 lượt. S1 đứng trước S5 khi cùng 42 ghế. |
| Lịch đã xếp theo giờ | 1 lượt, không đổi chỗ |
| Lịch đã xếp theo giờ, đổi chỗ S4 và S3 | 2 lượt, lượt đầu sửa cặp lệch và lượt sau xác nhận |
| Lịch rỗng | `([], 0)` |
| Xem theo giờ rồi theo ghế | Lịch gốc vẫn là `[S1, S2, S3, S4, S5]` |
| Đặt 5 vé S3 rồi đặt thêm 1 | Lần đầu còn 0 ghế, lần sau bị từ chối và số ghế vẫn là 0 |

### 4.5. Chi phí xử lý

Gọi n là số suất, coi độ dài mỗi trường dữ liệu là hữu hạn và nhỏ.

- Lịch đã xếp có ít nhất hai suất cần đúng n − 1 lần so sánh cặp, thời gian O(n). Lịch chỉ lệch một cặp kề trên năm suất cần hai lượt.
- Trường hợp xấu nhất có n(n − 1)/2 lần so sánh cặp, thời gian O(n²).
- Vòng Bubble sort chỉ cần O(1) bộ nhớ phụ. Hàm `sort_shows` dùng O(n) bộ nhớ cho bản sao gồm n dòng, mỗi dòng bốn trường.
- Thêm suất cần kiểm tra trùng mã, đặt vé cần tìm mã. Mỗi thao tác mất O(n) thời gian trong trường hợp xấu nhất. Phép trừ ghế sau khi tìm thấy suất tốn O(1).

Bộ kiểm tra gốc `python kiem_tra.py` cho kết quả **4/4 mục đạt**, gồm kiểm tra nghiệp vụ, hai chế độ xếp, cờ dừng sớm và thao tác menu.
