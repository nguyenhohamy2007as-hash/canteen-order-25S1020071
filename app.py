# app.py - Mã nguồn khởi đầu
PHI_DONG_GOI = 6000  # Thay bằng 1000 * (chữ số cuối MSSV + 1)

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ


def them_vao_gio(ma_mon, so_luong):
    pass


def xem_gio_hang():
    pass


def thanh_toan(tien_khach_dua):
    pass


if __name__ == "__main__":
    print("Đặt món căng tin")

def _tim_mon(ma_mon):
    for item in mon:
        if item["ma"] == ma_mon:
            return item
    return None


def them_vao_gio(ma_mon, so_luong):
    if so_luong <= 0:
        return False

    item = _tim_mon(ma_mon)
    if item is None:
        return False

    so_luong_hien_tai = gio_hang.get(ma_mon, 0)
    if so_luong_hien_tai + so_luong > item["con_lai"]:
        return False

def them_vao_gio(ma_mon, so_luong):
    if so_luong <= 0:
        return False

    item = _tim_mon(ma_mon)
    if item is None:
        return False

    so_luong_hien_tai = gio_hang.get(ma_mon, 0)
    so_luong_moi = so_luong_hien_tai + so_luong
    if so_luong_moi > item["con_lai"]:
        return False

    gio_hang[ma_mon] = so_luong_moi
    return True

def xem_gio_hang():
    if not gio_hang:
        return 0

    tong_tien = 0
    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        if item is None:
            continue
        tong_tien += item["gia"] * so_luong

    return tong_tien

def xem_gio_hang():
    if not gio_hang:
        return 0

    tong_tien = 0
    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        if item is None:
            continue
        thanh_tien = item["gia"] * so_luong
        tong_tien += thanh_tien
        print(
            f"{item['ten']} | SL: {so_luong} | "
            f"Đơn giá: {item['gia']} | Thành tiền: {thanh_tien}"
        )

    return tong_tien

def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1

    tong_tien_mon = 0
    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        if item is None or so_luong > item["con_lai"]:
            return -1
        tong_tien_mon += item["gia"] * so_luong

    can_thanh_toan = tong_tien_mon + PHI_DONG_GOI
    if tien_khach_dua < can_thanh_toan:
        return -1

    return tien_khach_dua - can_thanh_toan


def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1

    tong_tien_mon = 0
    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        if item is None or so_luong > item["con_lai"]:
            return -1
        tong_tien_mon += item["gia"] * so_luong

    can_thanh_toan = tong_tien_mon + PHI_DONG_GOI
    if tien_khach_dua < can_thanh_toan:
        return -1

    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        item["con_lai"] -= so_luong

    gio_hang.clear()
    return tien_khach_dua - can_thanh_toan

def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1

    tong_tien_mon = 0
    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        if item is None or so_luong > item["con_lai"]:
            return -1
        tong_tien_mon += item["gia"] * so_luong

    can_thanh_toan = tong_tien_mon + PHI_DONG_GOI
    if tien_khach_dua < can_thanh_toan:
        return -1

    return tien_khach_dua - can_thanh_toan


def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1

    tong_tien_mon = 0
    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        if item is None or so_luong > item["con_lai"]:
            return -1
        tong_tien_mon += item["gia"] * so_luong

    can_thanh_toan = tong_tien_mon + PHI_DONG_GOI
    if tien_khach_dua < can_thanh_toan:
        return -1

    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        item["con_lai"] -= so_luong

    gio_hang.clear()
    return tien_khach_dua - can_thanh_toan