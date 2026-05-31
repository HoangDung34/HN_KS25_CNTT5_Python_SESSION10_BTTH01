cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    try:
        choice = int(input("""
        ==== SHOPEE CART MANAGEMENT SYSTEM ====

        1. Xem chi tiêt giỏ hàng & Tính tổng tiên
        2. Thêm sản phẩm mới / Cộng dôn sô lượng
        3. Cập nhật sô lượng của một sản phẩm
        4. Xóa sản phẩm khỏi giỏ hàng
        5. Thoát chương trình

        Mời bạn chọn chức năng (1-5):
        """))
    except:
        print("Vui lòng chọn đúng định dạng số !!!")
        continue

    match choice:
        case 1:
            if len(cart_items) == 0:
                print("giỏ hàng trống")
            else:
                total_quantity = 0
                total_price = 0

                print("======================================== CHI TIẾT GIỎ HÀNG ========================================")
                print(f"{'STT':<5} | {'Mã SP':<5} | {"Tên sản phẩm":<30} | {"SL":<5} | {'Đơn giá':<20} | {'Thành Tiền':<20}")
                print("------------------------------------------------------------------------------------------------")
                
                for index, order in enumerate(cart_items, start=1):
                    into_money = order[2]*order[3]

                    total_quantity += order[2]
                    total_price += into_money

                    print(f"{index:<5} | {order[0]:<10} | {order[1]:<30} | {order[2]:<5} | {order[3]:<20,} | {into_money:,}")

                print("------------------------------------------------------------------------------------------------") 
                print(f"=> Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
                print(f"=> Tổng tiền thanh toán: {total_price:,} VNĐ")
        case 2:
            search_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            flag = False

            for i in range(len(cart_items)):
                if search_id == cart_items[i][0]:
                    flag = True

                    quantity = int(input("Nhập số lượng cần thêm: ")).strip().upper()

                    cart_items[i][2] += quantity
            if flag:
                print(f"Giỏ hàng mới sau khi nhập số lượng: {cart_items}")
            else:
                print("Mã sản phẩm không tồn tại trong giỏ hàng")
                new_id = input("Nhập mã sản phẩm mới: ").strip().upper()
                new_name = input("Nhập tên sản phẩm mới: ").strip()

                while True:
                    new_quantity = int(input("Nhập số lượng sản phẩm: "))
                    if new_quantity <= 0:
                        print("Hệ thống phải báo lỗi và không thực hiện thao tác")
                        continue
                    else:
                        break

                while True:
                    new_price = int(input("Nhập giá tiền sản phẩm: "))
                    if new_price <= 0:
                        print("Hệ thống phải báo lỗi và không thực hiện thao tác")
                        continue
                    else:
                        break

                cart_items.append([new_id, new_name, new_quantity, new_price])

                print("Thêm thành công")
        case 3:
            find_id = input("Nhập id cần tìm: ").strip().upper()
            find = False

            for item in cart_items:
                if find_id == item[0]:
                    find = True
                    while True:
                        new_quantity = int(input("Nhập số lượng sản phẩm mới: "))
                        if new_quantity <= 0:
                            print("Hệ thống phải báo lỗi và không thực hiện thao tác")
                            continue
                        else:
                            break
                    item[2] = new_quantity
            if find:
                print(f"giỏ hàng sau khi cập nhật số lượng: {cart_items}")
            else:
                print("Mã sản phẩm không tồn tại trong giỏ hàng")
        case 4:
            found_id = input("Nhập id cần xóa: ").strip().upper()
            found = False

            for product in cart_items:
                if found_id == product[0]:
                    found = True
                    cart_items.remove(product)
            if found:
                print(f"Đơn hàng sau khi xóa: {cart_items}")
            else:
                print("Mã sản phẩm không tồn tại trong giỏ hàng")
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại !!!")