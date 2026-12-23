"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def view_shows(shows):
    """Đọc lựa chọn ở menu phụ và hiển thị bản lịch đã xếp."""
    print("1. Theo giờ chiếu")
    print("2. Theo ghế trống")
    choice = input("Xếp theo (1-2): ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
        return

    mode = "gio" if choice == "1" else "ghe"
    rows, passes = sort_shows(shows, mode)
    for code, film, show_time, seats in rows:
        status = "Hết vé" if seats == 0 else f"{seats} ghế trống"
        print(f"{code} | {show_time} | {film} | {status}")
    print(f"(xếp xong sau {passes} lượt)")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    # Tạo lịch một lần để giữ các suất mới và số ghế sau mỗi lần đặt.
    shows = make_shows()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                view_shows(shows)
            elif choice == "2":
                code = input("Mã suất: ")
                film = input("Tên phim: ")
                time_text = input("Giờ chiếu (HH:MM): ")
                seats_text = input("Số ghế trống: ")
                new_code = add_show(shows, code, film, time_text, seats_text)
                print(f"Đã thêm suất {new_code}")
            elif choice == "3":
                code = input("Mã suất: ")
                qty_text = input("Số vé: ")
                remaining = book(shows, code, qty_text)
                print(f"Đặt vé thành công. Còn {remaining} ghế")
            elif choice == "4":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            break


if __name__ == "__main__":
    main()
