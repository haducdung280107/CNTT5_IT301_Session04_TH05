"""Nghiệp vụ lịch sử giao dịch ví ZaloPay của một người dùng.

Mỗi giao dịch là một list: [mã giao dịch, loại "NAP" hoặc "CHI", số tiền (đồng)]. Lịch sử xếp theo thời gian.
Số dư = tổng NAP - tổng CHI. Có hai cách cài: ĐỆ QUY (theo chỉ số, không cắt list) và VÒNG LẶP.
"""
import timeit

RECURSION_SAFE = 500           # lịch sử dài hơn mức này thì không dùng bản đệ quy
SAMPLE_TXS = [
    ["ZP001", "NAP", 500000], ["ZP002", "CHI", 45000], ["ZP003", "CHI", 120000],
    ["ZP004", "NAP", 200000], ["ZP005", "CHI", 89000], ["ZP006", "CHI", 35000],
]


def make_txs():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return [t[:] for t in SAMPLE_TXS]


def make_big_txs(n):
    """Có sẵn. Lịch sử giả lập n giao dịch."""
    return [[f"ZP{k}", "NAP" if k % 3 == 0 else "CHI", 1000 + k % 9 * 1000] for k in range(n)]


def money(amount):
    """Có sẵn. 411000 -> "411.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def net_rec(txs, i=0):
    """Số dư của txs[i:]. Đệ quy theo chỉ số i (không cắt list), không vòng lặp."""
    # Cơ sở: hết danh sách thì số dư phần còn lại là 0.
    if i >= len(txs):
        return 0
    loai = txs[i][1]
    tien = txs[i][2]
    if loai == "NAP":
        hien_tai = tien
    else:
        hien_tai = -tien
    return hien_tai + net_rec(txs, i + 1)


def net_loop(txs):
    """Số dư, viết bằng vòng lặp."""
    tong = 0
    for gd in txs:
        loai = gd[1]
        tien = gd[2]
        if loai == "NAP":
            tong += tien
        elif loai == "CHI":
            tong -= tien
    return tong


def balance(txs):
    """Trả về bộ (số dư, "đệ quy" hoặc "vòng lặp"): dùng net_rec khi len(txs) <= RECURSION_SAFE, ngược lại dùng net_loop."""
    if len(txs) <= RECURSION_SAFE:
        return (net_rec(txs, 0), "đệ quy")
    return (net_loop(txs), "vòng lặp")


def largest_spend(txs, i=0):
    """Khoản CHI lớn nhất trong txs[i:] (giao dịch, list) hoặc None; bằng nhau lấy khoản đứng trước.
    Đệ quy theo chỉ số, không vòng lặp, không max()."""
    if i >= len(txs):
        return None
    lon_nhat_sau = largest_spend(txs, i + 1)
    gd = txs[i]
    loai = gd[1]
    tien = gd[2]
    if loai != "CHI":
        return lon_nhat_sau
    if lon_nhat_sau is None or tien >= lon_nhat_sau[2]:
        return gd
    return lon_nhat_sau


def add_tx(txs, kind_text, amount_text):
    """Ghi giao dịch vào cuối lịch sử, mã "ZP" + số thứ tự 3 chữ số; trả về giao dịch. Lỗi (lịch sử giữ nguyên):
    "Loại phải là NAP hoặc CHI", "Số tiền phải là số nguyên dương", "Số dư không đủ: còn <tiền>"."""
    loai = kind_text.strip().upper()
    if loai != "NAP" and loai != "CHI":
        raise ValueError("Loại phải là NAP hoặc CHI")

    tien_str = amount_text.strip()
    if not tien_str.isdigit():
        raise ValueError("Số tiền phải là số nguyên dương")
    tien = int(tien_str)
    if tien <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    so_du_hien_tai = balance(txs)[0]
    if loai == "CHI" and tien > so_du_hien_tai:
        raise ValueError(f"Số dư không đủ: còn {money(so_du_hien_tai)}")

    stt = len(txs) + 1
    ma = f"ZP{stt:03d}"
    gd_moi = [ma, loai, tien]
    txs.append(gd_moi)
    return gd_moi


def benchmark(sizes, number=20):
    """Với từng n trong sizes, trên make_big_txs(n): đo bằng timeit một lần net_rec và net_loop (ms).
    Trả về list bộ (n, ms đệ quy, ms vòng lặp)."""
    ket_qua = []
    for n in sizes:
        ds = make_big_txs(n)
        t_rec = timeit.timeit(lambda: net_rec(ds, 0), number=number) * 1000
        t_loop = timeit.timeit(lambda: net_loop(ds), number=number) * 1000
        ket_qua.append((n, t_rec, t_loop))
    return ket_qua


def recursion_fails(n):
    """True nếu net_rec trên make_big_txs(n) gặp RecursionError, False nếu chạy được."""
    ds = make_big_txs(n)
    try:
        net_rec(ds, 0)
        return False
    except RecursionError:
        return True
