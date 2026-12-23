"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    value = text.strip()
    message = "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"
    if len(value) != 5 or value[2] != ":":
        raise ValueError(message)

    hour, minute = value[:2], value[3:]
    if not value.isascii() or not hour.isdigit() or not minute.isdigit():
        raise ValueError(message)
    if not (8 <= int(hour) <= 23 and 0 <= int(minute) <= 59):
        raise ValueError(message)
    return value


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code = code.strip().upper()
    for show in shows:
        if show[0].strip().upper() == code:
            return show
    raise ValueError(f"Không có suất {code}")


def _read_number(text, lower, upper, message):
    """Đọc số nguyên trong khoảng cho phép, dùng chung cho số ghế và số vé."""
    text = text.strip()
    if not text.isascii() or not text.isdigit():
        raise ValueError(message)
    try:
        number = int(text)
    except ValueError:
        # Chuỗi quá nhiều chữ số cũng phải báo đúng lỗi nghiệp vụ.
        raise ValueError(message) from None
    if not lower <= number <= upper:
        raise ValueError(message)
    return number


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code = code.strip().upper()
    if not code or any(show[0].strip().upper() == code for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {code}")

    film = film.strip()
    if not film:
        raise ValueError("Tên phim không được để trống")
    show_time = check_time(time_text)
    seats = _read_number(seats_text, 0, 200, "Số ghế phải là số nguyên từ 0 đến 200")

    # Chỉ ghi vào lịch sau khi tất cả dữ liệu đều hợp lệ.
    shows.append([code, film, show_time, seats])
    return code


def _comes_before(a, b, mode):
    """Trả về True nếu suất a cần đứng trước suất b."""
    if mode == "gio" and a[2] != b[2]:
        return a[2] < b[2]
    if mode == "ghe" and a[3] != b[3]:
        return a[3] > b[3]
    return a[0].strip().upper() < b[0].strip().upper()


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    if mode not in ("gio", "ghe"):
        raise ValueError("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")

    # Mỗi dòng được sao chép để kết quả xem độc lập với lịch gốc.
    rows = [show.copy() for show in shows]
    passes = 0
    for end in range(len(rows) - 1, 0, -1):
        swapped = False
        for j in range(end):
            if _comes_before(rows[j + 1], rows[j], mode):
                rows[j], rows[j + 1] = rows[j + 1], rows[j]
                swapped = True

        # Tính cả lượt kiểm tra cuối cùng không có cặp nào đổi chỗ.
        passes += 1
        if not swapped:
            break
    return rows, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    quantity = _read_number(qty_text, 1, 10, "Số vé phải từ 1 đến 10")
    if quantity > show[3]:
        raise ValueError(f"Suất {show[0].strip().upper()} chỉ còn {show[3]} ghế")

    # Chỉ thay đổi số ghế khi đặt vé thành công.
    show[3] -= quantity
    return show[3]
