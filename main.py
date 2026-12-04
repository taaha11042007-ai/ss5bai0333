from van_don import make_parcels, normalize, is_valid, check_digit, invalid_codes, receive


def show_menu():
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    choice = input("Chọn: ").strip()

    if choice == "1":
        code_text = input("Mã vận đơn: ")

        try:
            code = normalize(code_text)

            if is_valid(code):
                print(f"Mã {code} hợp lệ.")
            else:
                print(f"Mã {code} sai chữ số kiểm tra.")

        except ValueError as error:
            print(f"Lỗi: {error}")

    elif choice == "2":
        body = input("9 chữ số đầu: ").strip()

        try:
            full_code = check_digit(body)
            print(f"Mã đầy đủ: JT{full_code}")

        except ValueError as error:
            print(f"Lỗi: {error}")

    else:
        print("Lựa chọn không hợp lệ.")


def main():
    parcels = make_parcels()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            check_menu()

        elif choice == "2":
            code_text = input("Mã vận đơn: ")
            name = input("Người nhận: ")

            try:
                parcel = receive(parcels, code_text, name)
                print(f"Đã nhận đơn: {parcel[0]} - {parcel[1]}")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            code_text = input("Nhập các mã vận đơn, cách nhau bằng dấu phẩy: ")

            if code_text.strip() == "":
                codes = []
            else:
                codes = code_text.split(",")

            wrong_codes = invalid_codes(codes)
            total = len(codes)
            valid_count = total - len(wrong_codes)

            print(f"Hợp lệ {valid_count}/{total} mã.")

            if wrong_codes:
                print(f"Mã sai: {', '.join(wrong_codes)}")

        elif choice == "4":
            if len(parcels) == 0:
                print("Chưa có đơn nào được nhận.")
            else:
                print("===== DANH SÁCH ĐƠN ĐÃ NHẬN =====")

                for parcel in parcels:
                    print(f"Mã vận đơn: {parcel[0]} - Người nhận: {parcel[1]}")

        elif choice == "5":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()