order_list = ["GE001", "GE002", "GE003"]
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    
    user_choice = input("Vui lòng chọn chức năng (1-4): ").strip()
    
    if not user_choice.isdigit() or int(user_choice) < 1 or int(user_choice) > 4:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    
    choice = int(user_choice)
    
    if choice == 4:
        print("Thoát chương trình.")
        break
        
    elif choice == 1:
        if not order_list:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for index, order_code in enumerate(order_list, 1):
                print(f"{index}. {order_code}")
                
    elif choice == 2:
        new_order = input("Nhập mã đơn hàng mới: ")
        new_order = new_order.strip().upper()
        
        if new_order == "":
            print("Lỗi: Mã đơn hàng không được để trống!")
        else:
            order_list.append(new_order)
            print(f"Đã thêm thành công đơn hàng: {new_order}")
            
    elif choice == 3:
        delete_order = input("Nhập mã đơn hàng cần xóa: ")
        delete_order = delete_order.strip().upper()
        
        if delete_order in order_list:
            order_list.remove(delete_order)
            print(f"Đã xóa thành công đơn hàng: {delete_order}")
        else:
            print("Không tìm thấy mã đơn hàng cần xóa!")