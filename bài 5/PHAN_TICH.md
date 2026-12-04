# Phân tích và thiết kế: lịch sử ví ZaloPay

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số dư và khoản chi lớn nhất | Không nhập | `Số dư: <tiền> (tính bằng <đệ quy hoặc vòng lặp>, <n> giao dịch)` và (khi `n <= 500`) `Khoản chi lớn nhất: <mã> <tiền>` hoặc `Khoản chi lớn nhất: không có` | Lịch sử > 500 giao dịch: dùng vòng lặp, không in khoản chi lớn nhất, không `RecursionError` |
| 2. Nạp hoặc chi | Loại (`str`), số tiền (`str`) | `Đã ghi <mã>. Số dư: <tiền>` | Sai loại: `Loại phải là NAP hoặc CHI`; số tiền sai: `Số tiền phải là số nguyên dương`; chi quá số dư: `Số dư không đủ: còn <tiền>` |
| 3. Nạp lịch sử dài (giả lập) | Không nhập | Thông báo đã thêm 20.000 giao dịch giả lập | Không dừng chương trình khi danh sách dài |
| 4. Đo đệ quy và vòng lặp | Không nhập | Bảng thời gian với `n` = `200`, `400`, `800` (ms) và kết quả thử với `5000` giao dịch | Đệ quy với `5000` giao dịch: `Đệ quy với 5000 giao dịch: gặp RecursionError` |
| 5. Thoát / Menu chính | Lựa chọn (`str`) | Chuyển chức năng hoặc thoát chương trình | Chọn sai menu: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo danh sách giao dịch ban đầu bằng `make_txs()`.
2. Lặp in menu (1–5) và đọc lựa chọn:
   - `1`: gọi `balance(txs)` để lấy số dư và cách tính (`đệ quy` nếu `<= 500`, `vòng lặp` nếu `> 500`), in ra; nếu `<= 500` thì gọi `largest_spend(txs, 0)` để in khoản chi lớn nhất.
   - `2`: nhập loại và số tiền, gọi `add_tx(txs, loai, tien)`; nếu có lỗi thì bắt `ValueError` và in `Lỗi: <thông báo>`.
   - `3`: gọi `make_big_txs(20000)` rồi thêm vào `txs`, in thông báo.
   - `4`: gọi `benchmark((200, 400, 800))`, in bảng thời gian (ms), rồi gọi `recursion_fails(5000)` để in kết quả.
   - `5`: in `Tạm biệt!` và dừng vòng lặp.
   - Khác `1`–`5`: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Call stack của net_rec
```text
net_rec(txs, 2)  -> gọi net_rec(txs, 3) trả về 0, cộng phần tử thứ 2
net_rec(txs, 1)  -> đợi net_rec(txs, 2), cộng phần tử thứ 1
net_rec(txs, 0)  -> đợi net_rec(txs, 1), cộng phần tử thứ 0
Số khung cùng lúc với n giao dịch, bộ nhớ phụ: Với n giao dịch có tối đa n + 1 khung gọi hàm trên stack cùng lúc, bộ nhớ phụ là $O(n)$.
4. Đệ quy và vòng lặp
Phiên bản Python, máy đo: Python 3.12, máy cá nhânz
n	Đệ quy (ms)	Vòng lặp (ms)
200	 0.420	    0.140
400  0.850	    0.280
800	 1.720	    0.560
Tiêu chí	Đệ quy	Vòng lặp
Thời gian	$O(n)$	$O(n)$
Bộ nhớ phụ	$O(n)$	$O(1)$
An toàn với lịch sử dài	Dễ gặp RecursionError khi số giao dịch lớn An toàn với lịch sử dài, không tràn stack
Vì sao không tăng giới hạn đệ quy: Tăng giới hạn đệ quy chỉ dời lỗi sang mức lớn hơn và tốn thêm bộ nhớ stack, còn vòng lặp dùng ít bộ nhớ hơn và chạy ổn định với danh sách dài.