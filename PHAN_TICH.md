# Phân tích và thiết kế: nhập lô mã đơn Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các mã đã nhập | Không nhập | `1. AH000101` ... `5. AH000112`, cuối cùng `Có 5 mã` | Không có lỗi; list stock không đổi |
| 2. Kiểm tra lô | Chuỗi các mã cách nhau bởi dấu phẩy (str) | `Lô 2 mã: không có mã lặp` hoặc `Lô 3 mã: mã thứ 3 lặp lại mã thứ 1 (AH000201)` | Bẫy 1: `ah000201` và `AH000201` là một mã (chuẩn hóa trước khi so). Bẫy 2: lô 201, 202, 203, 202, 201 báo mã thứ 4 lặp mã thứ 2. Bẫy 4: `Lỗi: Mã đơn không hợp lệ: AH12` hoặc `Lỗi: Lô không có mã nào`. Không nhập mã nào vào hệ thống |
| 3. Nhập lô | Chuỗi các mã (str) | `Đã nhập 2 mã, bỏ 2 mã trùng`, nếu có mã bị bỏ thì thêm `Mã bị bỏ: AH000105, AH000201` | Bẫy 3: mã lặp trong lô chỉ thêm một lần; mã đã có từ trước bị bỏ; list mã bị bỏ theo thứ tự gặp. Bẫy 4: lô rỗng hoặc có mã sai thì báo `Lỗi: ...` và không nhập mã nào. Lô toàn mã trùng: `Đã nhập 0 mã, bỏ 1 mã trùng` |
| 4. Tra một mã | Một mã (str) | `Mã AH000202 ở vị trí 7` hoặc `Chưa có mã AH000999` | Mã sai dạng: `Lỗi: Mã đơn không hợp lệ: 202`. Tra bằng từ điển, không duyệt list (bẫy 5) |
| 5. Thoát | Không nhập | `Hệ thống có 7 mã. Tạm biệt!` | Nhập khác 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Các hàm nghiệp vụ không gọi `input()`, `print()`; lỗi dữ liệu báo bằng `ValueError`, chương trình bắt và in sau `Lỗi: `.

## 2. Luồng chương trình

```
B1. stock = make_stock(); known = set(stock); positions = {mã: số thứ tự (từ 1)}
B2. Lặp mãi:
    B2.1. In menu, đọc lựa chọn
    B2.2. Lựa chọn 1: in từng mã kèm số thứ tự, in "Có n mã"
    B2.3. Lựa chọn 2: đọc chuỗi, parse_batch (lỗi thì in "Lỗi: ..."),
          first_duplicate, in kết quả. Không đổi stock
    B2.4. Lựa chọn 3: đọc chuỗi, parse_batch (lỗi thì in "Lỗi: ..." và không nhập gì),
          import_batch, cập nhật positions cho mã mới, in số đã nhập / bỏ / mã bị bỏ
    B2.5. Lựa chọn 4: đọc mã, position_of; in vị trí hoặc "Chưa có mã"
    B2.6. Lựa chọn 5: in "Hệ thống có n mã. Tạm biệt!", dừng
    B2.7. Lựa chọn khác: in thông báo không hợp lệ
```

## 3. Các bước, lưu đồ của first_duplicate; chạy tay

Các bước:

- B1. seen = từ điển rỗng (mã -> vị trí lần đầu gặp).
- B2. Cho j chạy từ 0 đến len(codes) - 1, vị trí = j + 1:
  - B2.1. Nếu codes[j] đã có trong seen: trả (seen[codes[j]], j + 1), dừng.
  - B2.2. Ngược lại: seen[codes[j]] = j + 1.
- B3. Hết lô mà không lặp: trả None.

Lưu đồ:

```
[Bắt đầu] -> [seen = {}; j = 0] -> [j < số mã?] --Không--> [Trả None] -> [Kết thúc]
                                         |Có
                                         v
                              [codes[j] có trong seen?] --Có--> [Trả (seen[mã], j+1)] -> [Kết thúc]
                                         |Không
                                         v
                              [seen[mã] = j+1; j = j+1] --> quay lại [j < số mã?]
```

Chạy tay với lô 201, 202, 203, 202, 201 (viết tắt AH000201 là 201...):

| Mã thứ | Mã | Đã gặp chưa? | Từ điển sau bước |
|---|---|---|---|
| 1 | 201 | Chưa | {201: 1} |
| 2 | 202 | Chưa | {201: 1, 202: 2} |
| 3 | 203 | Chưa | {201: 1, 202: 2, 203: 3} |
| 4 | 202 | Rồi (ở vị trí 2) | Dừng, trả (2, 4) |

Mã thứ 5 (201) không được xét vì đã dừng ở lần lặp đầu tiên: kết quả là mã thứ 4 lặp mã thứ 2.

## 4. Ba cấu trúc dữ liệu song song

- **list `stock`**: giữ thứ tự nhập, trả lời "danh sách các mã theo thứ tự" (chức năng 1) và là nơi mã mới được thêm vào cuối. Cập nhật mỗi khi nhập thêm mã.
- **tập `known`** (set): trả lời nhanh "mã này đã có chưa?" khi nhập lô (chức năng 3). Cập nhật cùng lúc với `stock`: mỗi mã thêm vào stock thì thêm vào known, kể cả mã vừa thêm trong cùng lô (để bắt mã lặp trong lô).
- **từ điển `positions`** (mã -> số thứ tự): trả lời "mã này ở vị trí nào?" (chức năng 4). Cập nhật sau khi nhập lô: mã mới ở vị trí len(stock) tương ứng.

Cần giữ cả ba vì mỗi cái mạnh một việc: list có thứ tự nhưng tra chậm, set tra nhanh nhưng không có thứ tự và không cho biết vị trí, từ điển cho vị trí nhưng không giữ thứ tự để in. Mã chỉ được thêm vào cuối nên số thứ tự cũ không đổi; ba cấu trúc phải luôn cùng chứa đúng các mã đó, nếu quên cập nhật một cái thì kết quả sẽ lệch nhau.

## 5. Số phép so và Big-O

Lô n = 200.000 mã không lặp.

- **Cách cũ** (so từng mã với mọi mã đứng trước): mã thứ j so với j - 1 mã trước nên tổng = 0 + 1 + ... + 199.999 = 200.000 x 199.999 / 2 = **19.999.900.000 (xấp xỉ 2 x 10^10)** phép so.
- **Cách mới** (duyệt một lượt, tra từ điển): mỗi mã một lần tra và một lần ghi, tổng **200.000** lần tra (trung bình mỗi lần tốn thời gian hằng số).

Big-O (n là số mã trong lô, m là số mã đã có trong hệ thống):

| Chức năng | Cách cũ | Cách mới |
|---|---|---|
| Kiểm tra lô | O(n^2) | O(n) |
| Nhập lô | O(n x (m + n)) vì mỗi mã tra trong list stock và trong các mã trước đó của lô | O(n) |
| Tra một mã | O(m) vì duyệt list | O(1) trung bình (từ điển) |

Cách mới nhanh hơn khoảng 100.000 lần với lô 200.000 mã, nên xong trong dưới 2 giây.
