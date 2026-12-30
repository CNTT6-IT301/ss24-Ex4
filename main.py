"""Chương trình menu dòng lệnh nhập lô mã đơn Ahamove. Chạy: python main.py"""
from nhap_lo import make_stock, normalize, parse_batch, first_duplicate, import_batch, position_of


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>". Giữ tập known và từ điển positions song song với list stock."""
    stock = make_stock()  # list mã theo thứ tự nhập
    known = set(stock)  # tập mã đã có, để hỏi "có chưa?"
    positions = {}  # từ điển mã -> số thứ tự, để hỏi "ở vị trí nào?"
    for i in range(len(stock)):
        positions[stock[i]] = i + 1
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            for i in range(len(stock)):
                print("%d. %s" % (i + 1, stock[i]))
            print("Có %d mã" % len(stock))
        elif choice == "2":
            text = input("Các mã (cách nhau bởi dấu phẩy): ")
            try:
                codes = parse_batch(text)
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue
            result = first_duplicate(codes)
            if result is None:
                print("Lô %d mã: không có mã lặp" % len(codes))
            else:
                first, second = result
                print("Lô %d mã: mã thứ %d lặp lại mã thứ %d (%s)" % (len(codes), second, first, codes[second - 1]))
        elif choice == "3":
            text = input("Các mã (cách nhau bởi dấu phẩy): ")
            try:
                codes = parse_batch(text)
            except ValueError as error:
                # lô sai: không nhập mã nào
                print("Lỗi: " + str(error))
                continue
            old_size = len(stock)
            added, skipped = import_batch(stock, known, codes)
            # cập nhật từ điển cho các mã mới thêm
            for i in range(old_size, len(stock)):
                positions[stock[i]] = i + 1
            print("Đã nhập %d mã, bỏ %d mã trùng" % (added, len(skipped)))
            if len(skipped) > 0:
                print("Mã bị bỏ: " + ", ".join(skipped))
        elif choice == "4":
            text = input("Mã cần tra: ")
            try:
                position = position_of(positions, text)
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue
            code = normalize(text)
            if position is None:
                print("Chưa có mã %s" % code)
            else:
                print("Mã %s ở vị trí %d" % (code, position))
        elif choice == "5":
            print("Hệ thống có %d mã. Tạm biệt!" % len(stock))
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
