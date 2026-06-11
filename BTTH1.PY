import logging
import os
import re

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    """Lỗi số tiền không hợp lệ"""
    pass


class InsufficientBalanceError(Exception):
    """Lỗi số dư không đủ"""
    pass


class Wallet:
    """Lớp quản lý ví MoMo"""

    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        """Nạp tiền vào ví"""

        if amount <= 0:
            raise InvalidAmountError

        self.balance += amount

        logging.info(
            f"Deposit successful: +{amount} VND. "
            f"Current Balance: {self.balance}"
        )

    def transfer(self, phone, amount):
        """Chuyển tiền"""

        if amount <= 0:
            raise InvalidAmountError

        if amount > self.balance:
            raise InsufficientBalanceError

        if amount >= 10000000:
            logging.warning(
                f"High value transaction detected: "
                f"{amount} VND to {phone}"
            )

        self.balance -= amount

        logging.info(
            f"Transfer successful: -{amount} VND to {phone}. "
            f"Current Balance: {self.balance}"
        )

    def show_balance(self):
        """Xem số dư"""

        logging.info(
            f"Balance checked. Current Balance: {self.balance}"
        )

        print(f"Số dư hiện tại: {self.balance:,} VND")


def check_phone(phone):
    """Kiểm tra số điện thoại"""

    return bool(re.fullmatch(r"\d{10}", phone))


def show_logs():
    """Hiển thị 5 log gần nhất"""

    if not os.path.exists("momo_transactions.log"):
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")
        return

    with open(
        "momo_transactions.log",
        "r",
        encoding="utf-8"
    ) as file:
        lines = file.readlines()

    if len(lines) == 0:
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")
        return

    print("\n--- 5 SỰ KIỆN GẦN NHẤT ---")

    for line in lines[-5:]:
        print(line.strip())


def deposit_money(wallet):
    """Chức năng nạp tiền"""

    print("\n--- NẠP TIỀN VÀO VÍ ---")

    while True:
        try:
            amount = int(
                input("Nhập số tiền cần nạp: ")
            )

            wallet.deposit(amount)

            print(
                f"Nạp tiền thành công: "
                f"+{amount:,} VND"
            )

            print(
                f"Số dư hiện tại: "
                f"{wallet.balance:,} VND"
            )
            break

        except ValueError:
            logging.error(
                "ValueError: Invalid numeric input "
                "for deposit."
            )

            print("Lỗi: Vui lòng nhập số hợp lệ.")

        except InvalidAmountError:
            logging.error(
                f"InvalidAmountError: "
                f"Attempted to process {amount} VND."
            )

            print(
                "Lỗi: Số tiền giao dịch "
                "phải lớn hơn 0."
            )


def transfer_money(wallet):
    """Chức năng chuyển tiền"""

    print("\n--- CHUYỂN TIỀN ---")

    phone = input(
        "Nhập số điện thoại người nhận: "
    )

    if not check_phone(phone):
        print(
            "Số điện thoại không đúng định dạng."
        )
        return

    try:
        amount = int(
            input("Nhập số tiền cần chuyển: ")
        )

        wallet.transfer(phone, amount)

        print(
            f"\nChuyển tiền thành công tới "
            f"{phone}"
        )

        print(
            f"Số tiền đã chuyển: "
            f"{amount:,} VND"
        )

        print(
            f"Số dư còn lại: "
            f"{wallet.balance:,} VND"
        )

    except ValueError:
        logging.error(
            "ValueError: Invalid numeric input "
            "for transfer."
        )

        print("Lỗi: Vui lòng nhập số hợp lệ.")

    except InvalidAmountError:
        logging.error(
            f"InvalidAmountError: "
            f"Attempted to process {amount} VND."
        )

        print(
            "Lỗi: Số tiền giao dịch "
            "phải lớn hơn 0."
        )

    except InsufficientBalanceError:
        logging.error(
            f"InsufficientBalanceError: "
            f"Attempted to transfer {amount} VND "
            f"with balance {wallet.balance} VND."
        )

        print(
            "Giao dịch thất bại: "
            "Số dư của bạn không đủ."
        )


def menu():
    """Hiển thị menu"""

    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")


def main():
    """Hàm chính"""

    wallet = Wallet()

    while True:
        menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            deposit_money(wallet)

        elif choice == "2":
            transfer_money(wallet)

        elif choice == "3":
            show_logs()

        elif choice == "4":
            print("\n--- SỐ DƯ VÍ MOMO ---")
            wallet.show_balance()

        elif choice == "5":
            logging.info("System shutdown")
            print(
                "Cảm ơn bạn đã sử dụng dịch vụ."
            )
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()