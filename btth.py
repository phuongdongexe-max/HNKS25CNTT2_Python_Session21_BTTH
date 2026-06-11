import logging
logging.basicConfig(
    filename="momo_transactions.log", 
    level=logging.DEBUG, format="%(levelname)s: %(message)s", 
    encoding="utf-8"
)
balance=0
history=[]
while True:
    print("========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    choice=input("Chọn chức năng (1-5): ")
    match choice:
        case "1":
            try:
                deposit_amount=int(input("Nhập số tiền cần nạp: "))
                if deposit_amount>0:
                    balance+=deposit_amount
                    print(f"Nạp tiền thành công: +{deposit_amount} VND")
                    history.append(f"Nạp tiền: +{deposit_amount} VND")
                    logging.debug(f"Nạp tiền thành công: +{deposit_amount}")
                else:
                    print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
                    logging.debug("Lỗi nạp tiền: số tiền <= 0")
            except ValueError:
                print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
                logging.debug("Lỗi nạp tiền: Giá trị không hợp lệ (ValueError)")
        case "2":
            phone_number=input("Nhập số điện thoại người nhận: ")
            if len(phone_number)==10 and phone_number.isdigit():
                try:
                    transfer_amount=int(input("Nhập số tiền cần chuyển: "))
                    if transfer_amount<=0:
                        print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
                        logging.debug("Lỗi chuyển tiền: số tiền <= 0")
                    elif transfer_amount>balance:
                        print("Giao dịch thất bại: Số dư của bạn không đủ.")
                        logging.debug("Lỗi chuyển tiền: không đủ số dư")
                    else:
                        balance-=transfer_amount
                        print(f"Chuyển tiền thành công tới số điện thoại {phone_number}.")
                        history.append(f"Chuyển tiền: -{transfer_amount} VND tới {phone_number}")
                        logging.debug(f"Chuyển tiền thành công: -{transfer_amount} tới {phone_number}")
                except ValueError:
                    print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
                    logging.debug("Lỗi chuyển tiền: Giá trị không hợp lệ (ValueError)")
            else:
                print("Lỗi: Số điện thoại phải gồm đúng 10 chữ số.")
                logging.debug("Lỗi chuyển tiền: Định dạng số điện thoại không hợp lệ")
        case "3":
            if len(history)==0:
                print("Chưa có lịch sử giao dịch nào trong hệ thống.")
                logging.debug("Xem lịch sử: Trống")
            else:
                for i in range(len(history)):
                    print(f"{i+1}. {history[i]}")
                logging.debug("Xem lịch sử: Thành công")
        case "4":
            print(f"Số dư hiện tại: {balance} VND")
            logging.debug("Xem số dư: Thành công")
        case "5":
            print("Cảm ơn bạn đã sử dụng dịch vụ!")
            logging.debug("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")
            logging.debug("Lựa chọn không hợp lệ")