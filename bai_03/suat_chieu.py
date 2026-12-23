
"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Kiểm tra giờ chiếu và trả về chuỗi đã bỏ khoảng trắng."""
    time_text = text.strip()

    # Kiểm tra định dạng HH:MM.
    if len(time_text) != 5 or time_text[2] != ":":
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    if not (time_text[:2].isdigit() and time_text[3:].isdigit()):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    hour = int(time_text[:2])
    minute = int(time_text[3:])

    if hour < 8 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    return time_text


def find_show(shows, code):
    """Tìm suất theo mã, không phân biệt chữ hoa chữ thường."""
    code = code.strip().upper()

    for show in shows:
        if show[0].upper() == code:
            return show

    raise ValueError(f"Không có suất {code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất chiếu mới và trả về mã suất."""
    code = code.strip().upper()
    film = film.strip()

    # Kiểm tra mã suất.
    if not code or any(show[0].upper() == code for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {code}")

    # Kiểm tra tên phim.
    if not film:
        raise ValueError("Tên phim không được để trống")

    # Kiểm tra giờ chiếu.
    time_text = check_time(time_text)

    # Kiểm tra số ghế.
    try:
        seats = int(seats_text.strip())
        if str(seats) != seats_text.strip():
            raise ValueError
    except (ValueError, AttributeError):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    if seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([code, film, time_text, seats])
    return code


def sort_shows(shows, mode):
    """Trả về bản sao đã xếp bằng Bubble sort có cờ dừng sớm."""
    # Tạo bản sao để không thay đổi lịch gốc.
    result = [show[:] for show in shows]

    if not result:
        return result, 0

    passes = 0

    # Bubble sort có cờ dừng sớm.
    for i in range(len(result) - 1):
        swapped = False
        passes += 1

        for j in range(len(result) - 1 - i):
            a = result[j]
            b = result[j + 1]

            # So sánh theo giờ tăng dần.
            if mode == "gio":
                if (a[2], a[0]) > (b[2], b[0]):
                    result[j], result[j + 1] = b, a
                    swapped = True

            # So sánh theo số ghế giảm dần.
            elif mode == "ghe":
                if (-a[3], a[0]) > (-b[3], b[0]):
                    result[j], result[j + 1] = b, a
                    swapped = True

        # Không có đổi chỗ thì dừng sớm.
        if not swapped:
            break

    return result, passes


def book(shows, code, qty_text):
    """Đặt vé và trả về số ghế còn lại."""
    code = code.strip().upper()

    # Kiểm tra số vé.
    try:
        qty = int(qty_text.strip())
        if str(qty) != qty_text.strip():
            raise ValueError
    except (ValueError, AttributeError):
        raise ValueError("Số vé phải từ 1 đến 10")

    if qty < 1 or qty > 10:
        raise ValueError("Số vé phải từ 1 đến 10")

    # Tìm suất chiếu.
    show = find_show(shows, code)

    # Kiểm tra số ghế còn lại.
    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    show[3] -= qty
    return show[3]
