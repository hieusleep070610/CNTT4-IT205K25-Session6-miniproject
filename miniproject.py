
qty_laptop = 0
qty_phone = 0
qty_tablet = 0

while True:
    print("---- MENU ----")
    print("1. Xem tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo tồn thấp")
    print("5. Thoát")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        print("\n--- TỒN KHO ---")

        print(f"Laptop ({qty_laptop}): ", end="")
        for i in range(qty_laptop):
            print("*", end="")
        print()

        print(f"Phone ({qty_phone}): ", end="")
        for i in range(qty_phone):
            print("*", end="")
        print()

        print(f"Tablet ({qty_tablet}): ", end="")
        for i in range(qty_tablet):
            print("*", end="")
        print()

    elif choice == "2":

        # chọn sản phẩm
        while True:
            print("1. Laptop | 2. Phone | 3. Tablet")
            sp = input("Chọn sản phẩm: ")
            if sp in ["1", "2", "3"]:
                break
            else:
                print(" Sai, nhập lại!")

        # nhập số lượng hợp lệ
        while True:
            try:
                so_luong = int(input("Nhập số lượng: "))
                if so_luong < 0:
                    print(" Không được nhập số âm!")
                    continue
                break
            except:
                print(" Phải nhập số!")

        # cộng kho
        if sp == "1":
            qty_laptop += so_luong
        elif sp == "2":
            qty_phone += so_luong
        else:
            qty_tablet += so_luong

        print(" Nhập kho thành công!")

    elif choice == "3":

        # chọn sản phẩm
        while True:
            print("1. Laptop | 2. Phone | 3. Tablet")
            sp = input("Chọn sản phẩm: ")
            if sp in ["1", "2", "3"]:
                break
            else:
                print(" Sai, nhập lại!")

        # nhập số lượng
        while True:
            try:
                so_luong = int(input("Nhập số lượng: "))
                if so_luong < 0:
                    print(" Không được nhập số âm!")
                    continue
                break
            except:
                print("Phải nhập số!")

        # trừ kho + kiểm tra
        if sp == "1":
            if so_luong > qty_laptop:
                print(" Không đủ hàng!")
            else:
                qty_laptop -= so_luong
                print(" Xuất kho thành công!")

        elif sp == "2":
            if so_luong > qty_phone:
                print(" Không đủ hàng!")
            else:
                qty_phone -= so_luong
                print(" Xuất kho thành công!")

        else:
            if so_luong > qty_tablet:
                print(" Không đủ hàng!")
            else:
                qty_tablet -= so_luong
                print(" Xuất kho thành công!")

    elif choice == "4":
        print("\n--- CẢNH BÁO ---")

        if qty_laptop < 5:
            print(" Laptop sắp hết!")
        if qty_phone < 5:
            print("  Phone sắp hết!")
        if qty_tablet < 5:
            print(" Tablet sắp hết!")

        if qty_laptop >= 5 and qty_phone >= 5 and qty_tablet >= 5:
            print("Tồn kho ổn")

    elif choice == "5":
        print(" Thoát chương trình")
        break

    else:
        print(" Chọn sai, nhập lại!")