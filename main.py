"""Menu CLI kiem tra voucher Lazada."""
from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """In menu chinh."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    """Menu xem toan bo hoac k voucher moi nhat."""
    print("1. Toàn bộ  2. k voucher gần nhất")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        if not vouchers:
            print("Lô voucher đang trống.")
            return
        for index, voucher in enumerate(vouchers, 1):
            print(f"{index}. {voucher[0]} | {voucher[1]}k")
        print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")
    elif choice == "2":
        try:
            count = int(input("Nhập số voucher cần xem: ").strip())
            if count <= 0:
                raise ValueError
        except ValueError:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        if not vouchers:
            print("Lô voucher đang trống.")
            return
        for index, voucher in enumerate(vouchers[-count:][::-1], 1):
            print(f"{index}. {voucher[0]} | {voucher[1]}k")
    else:
        print("Lựa chọn không hợp lệ.")


def duplicate_menu(vouchers):
    """Menu chon cach tim ma trung."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice == "1":
        duplicates = find_duplicates_v1(vouchers)
    elif choice == "2":
        duplicates = find_duplicates_v2(vouchers)
    else:
        print("Lựa chọn không hợp lệ.")
        return
    if not duplicates:
        print("Không có mã trùng.")
    else:
        print("Mã trùng: " + ", ".join(f"{code} ({count} lần)" for code, count in duplicates))


def benchmark_menu():
    """In bang benchmark."""
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    previous = None
    for n, time_v1, time_v2 in benchmark(SIZES):
        if previous is None:
            print(f"{n} | {time_v1:.1f} | {time_v2:.1f}")
        else:
            ratio_v1 = time_v1 / previous[0] if previous[0] else 0
            ratio_v2 = time_v2 / previous[1] if previous[1] else 0
            print(f"{n} | {time_v1:.1f} (x{ratio_v1:.1f}) | {time_v2:.1f} (x{ratio_v2:.1f})")
        previous = (time_v1, time_v2)


def main():
    """Vong lap menu chinh."""
    vouchers = make_vouchers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(vouchers)
        elif choice == "2":
            code = input("Mã voucher: ")
            value = input("Giá trị (nghìn đồng): ")
            try:
                voucher = issue(vouchers, code, value)
                print(f"Đã phát {voucher[0]} trị giá {voucher[1]}k. Lô có {len(vouchers)} voucher.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            duplicate_menu(vouchers)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa lô voucher. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
