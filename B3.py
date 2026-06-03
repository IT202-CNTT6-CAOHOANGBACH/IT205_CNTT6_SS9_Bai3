'''
    Phân tích & Thiết kế giải pháp
        Input
            Mã đơn hàng: string (có thể nhập thường, thừa khoảng trắng).
            Lựa chọn menu: int (1–4).
        Output
            Danh sách đơn hàng hiện tại (theo thứ tự).
            Thông báo thêm/xóa thành công hoặc lỗi.
            Thông báo thoát chương trình.
        Giải pháp
            Dùng list để lưu trữ đơn hàng.
            Các thao tác:
            Hiển thị: duyệt list, in ra theo số thứ tự. Nếu rỗng → báo "Danh sách trống".
            Thêm: chuẩn hóa input (strip(), upper()), thêm vào cuối bằng append().
            Xóa: chuẩn hóa input, dùng vòng lặp for item in list, kiểm tra item = key muốn xóa,nếu có → remove(), nếu không → báo lỗi.
            Thoát: break.
        Edge Cases
            Nhập mã đơn hàng viết thường/thừa khoảng trắng → chuẩn hóa.
            Xóa mã không tồn tại → báo lỗi.
            Nhập sai menu (ngoài 1–4 hoặc chữ cái) → báo lỗi, yêu cầu nhập lại.
        Pseudocode
        order_list = ["GE001", "GE002", "GE003"]

        while True:
            in menu
            choice = input()
            match choice:
                case "1": hiển thị danh sách
                case "2": nhập mã mới, chuẩn hóa, append
                case "3": nhập mã cần xóa, chuẩn hóa, kiểm tra rồi remove
                case "4": in "Thoát chương trình", break
                case _: báo lỗi
'''

# Danh sách đơn hàng ban đầu
order_list = ["GE001", "GE002", "GE003"]

while True:
    print('''
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
    ''')
    choice = input("Mời bạn chọn chức năng (1-4): ")

    match choice:
        case "1":
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for index, value in enumerate(order_list, start=1):
                    print(f"{index}. {value}")

        case "2":
            new_order = input("Nhập mã đơn hàng mới: ")
            new_order = new_order.strip().upper()
            order_list.append(new_order)
            print(f"Đã thêm đơn hàng {new_order} vào danh sách.")

        case "3":
            del_order = input("Nhập mã đơn hàng cần xóa: ")
            del_order = del_order.strip().upper()

            flag = False
            for item in order_list:
                if(item.strip().upper() == del_order):
                    order_list.remove(del_order)
                    print(f"Đã xóa đơn hàng {del_order} khỏi danh sách.")
                    flag = True

            if not flag:
                print("Không tìm thấy mã đơn hàng cần xóa!")
        case "4":
            print("Thoát chương trình!...")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")