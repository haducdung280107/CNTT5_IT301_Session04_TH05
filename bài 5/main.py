"""Chương trình menu dòng lệnh lịch sử ví ZaloPay. Chạy: python main.py"""
from vi_dien_tu import make_txs, make_big_txs, money, balance, largest_spend, add_tx, benchmark, recursion_fails

SIZES = (200, 400, 800)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ZALOPAY - LỊCH SỬ VÍ =====")
    print("1. Xem số dư và khoản chi lớn nhất")
    print("2. Nạp hoặc chi")
    print("3. Nạp lịch sử dài (giả lập)")
    print("4. Đo đệ quy và vòng lặp")
    print("5. Thoát")


def summary(txs):
    """Chức năng 1: in "Số dư: <tiền> (tính bằng <cách>, <n> giao dịch)" và khoản chi lớn nhất."""
    so_du, cach = balance(txs)
    so_luong = len(txs)
    print(f"Số dư: {money(so_du)} (tính bằng {cach}, {so_luong} giao dịch)")
    if so_luong <= 500:
        chi_lon_nhat = largest_spend(txs, 0)
        if chi_lon_nhat is None:
            print("Khoản chi lớn nhất: không có")
        else:
            print(f"Khoản chi lớn nhất: {chi_lon_nhat[0]} {money(chi_lon_nhat[2])}")


def benchmark_menu():
    """Chức năng 4: bảng thời gian với n = 200, 400, 800 và kết quả thử đệ quy với 5.000 giao dịch."""
    print("n | đệ quy (ms) | vòng lặp (ms)")
    for n, ms_rec, ms_loop in benchmark(SIZES):
        print(f"{n} | {ms_rec:.3f} | {ms_loop:.3f}")
    if recursion_fails(5000):
        print("Đệ quy với 5000 giao dịch: gặp RecursionError")
    else:
        print("Đệ quy với 5000 giao dịch: không gặp RecursionError")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    txs = make_txs()
    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()
        if chon == "1":
            summary(txs)
        elif chon == "2":
            loai = input("Loại (NAP/CHI): ")
            tien = input("Số tiền (đồng): ")
            try:
                gd = add_tx(txs, loai, tien)
                so_du_moi = balance(txs)[0]
                print(f"Đã ghi {gd[0]}. Số dư: {money(so_du_moi)}")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif chon == "3":
            them = make_big_txs(20000)
            for gd in them:
                txs.append(gd)
            print(f"Đã nạp thêm 20.000 giao dịch. Tổng cộng: {len(txs)} giao dịch.")
        elif chon == "4":
            benchmark_menu()
        elif chon == "5":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
