"""Nghiep vu kiem tra ma voucher Lazada."""
import timeit

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    """Tra ve ban sao lo voucher mau."""
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Tao lo gia lap n voucher, khoang 1% ma trung."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    """Phat voucher; ma trung van duoc phat."""
    code = str(code_text).strip().upper()
    if len(code) != 8 or not code.startswith("LZ") or not code.isascii() or not code.isalnum():
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")
    try:
        value = int(str(value_text).strip())
    except (TypeError, ValueError):
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")
    if value not in VALUES:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")
    voucher = [code, value]
    vouchers.append(voucher)
    return voucher


def total_value(vouchers):
    """Tinh tong gia tri lo voucher."""
    total = 0
    for voucher in vouchers:
        total += voucher[1]
    return total


def find_duplicates_v1(vouchers):
    """Dem tung ma bang cach duyet lai ca lo: O(n^2)."""
    result = []
    checked = []
    for voucher in vouchers:
        code = voucher[0]
        if code in checked:
            continue
        checked.append(code)
        count = 0
        for item in vouchers:
            if item[0] == code:
                count += 1
        if count > 1:
            result.append((code, count))
    result.sort()
    return result


def find_duplicates_v2(vouchers):
    """Sap xep ban sao ma roi dem lien tiep: O(n log n)."""
    codes = [voucher[0] for voucher in vouchers]
    codes.sort()
    result = []
    index = 0
    while index < len(codes):
        end = index + 1
        while end < len(codes) and codes[end] == codes[index]:
            end += 1
        if end - index > 1:
            result.append((codes[index], end - index))
        index = end
    return result


def benchmark(sizes, number=1):
    """Do thoi gian hai giai phap bang timeit, don vi ms."""
    rows = []
    for n in sizes:
        vouchers = make_big_vouchers(n)
        time_v1 = timeit.timeit(lambda: find_duplicates_v1(vouchers), number=number) * 1000 / number
        time_v2 = timeit.timeit(lambda: find_duplicates_v2(vouchers), number=number) * 1000 / number
        rows.append((n, time_v1, time_v2))
    return rows
