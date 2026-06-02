cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print (f"""
        SHOPEE CART MANAGER SYSTEM
        1. Xem chi tiết giỏ hàng và tính tổng tiền
        2. Thêm sản phẩm mới / Cộng dồng số lượng
        3. Cập nhật số lượng của 1 sản phẩm
        4. Xóa sản phẩm 
        5. Thoát chương trình """)
    
    choice = input ("Nhập lựa chọn: ")
    match choice:
        case "1":
            print ("- Chi tiết giỏ hàng -")
            print ("STT | Mã sp | Tên sản phẩm               | SL | Đơn giá             | Thành tiền           ")
            print ("-------------------------------------------------------------------------------------------")

            for i in range (0, len(cart_items)):
               print (f"{i + 1}   | {cart_items[i][0]}  | {cart_items[i][1]}        | {cart_items[i][2]} | {cart_items[i][3]}         | {cart_items[i][2] * cart_items[i][3]}     ")
        
        case "2":
            id_pro = input ("Nhập mã sản phẩm mới: ")
            name_pro = input ("Nhập tên sản phẩm mới: ")
            quantity = int(input ("Nhập số lượng: "))
            price = int(input ("Nhập đơn giá: "))

            flag = True
            for i in range (0, len(cart_items)):
                if cart_items[i][0] == id_pro.upper():
                    cart_items[i][2] += quantity
                    flag = False
                    break

            if flag == False:
                print ("Sản phẩm đã tồn tại, đã tiến hành cộng dồn!")
            else:
                cart_items.append ([id_pro.upper(), name_pro, quantity, price])
                print ("Đã thêm sản phẩm mới!")
        
        case "3":
            find_id = input ("Nhập mã sản phẩm: ")
            new_quantity = int(input ("Nhập số lượng mới: "))
            flag = False

            for i in range (len(cart_items)):
                if find_id.upper() == cart_items[i][0]:
                    cart_items[i][2] = new_quantity
                    flag = True
                    break
            if flag == False:
                print ("Không tìm thấy")
            else:
                print ("Đã cập nhật")
        case "4":
            del_id = input ("Nhập id để xóa: ").upper()

            flag = False
            for i in range (len(cart_items)):
                if del_id == cart_items[i][0]:
                    del cart_items[i]
                    print ("Xóa thành công")
                    flag = True
                    break
            
            if flag == False:
                print ("Không tìm thấy")

        case "5":
            print ("Thoát chương trình!")
            break
        
        case _:
            print ("Lựa chọn không hợp lệ")