"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity. Chạy: python main.py"""
from don_thuoc import (
    add_order,
    cancel_order,
    drop_cancelled,
    make_orders,
    merge_duplicates,
    money,
    reverse_in_place,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: "<i>. <mã> | <trạng thái> | <tiền>" từng đơn, rồi "Tổng: <n> đơn"; rỗng in "Chưa có đơn nào."."""
    if not orders:
        print("Chưa có đơn nào.")
        return

    for index, order in enumerate(orders, start=1):
        print(f"{index}. {order[0]} | {order[1]} | {money(order[2])}")
    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """Chức năng 4, menu phụ: 1 bỏ đơn hủy, 2 gộp đơn trùng liền nhau, 3 đảo thứ tự (mới nhất lên đầu)."""
    print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
    choice = input("Chọn thao tác: ").strip()

    if choice == "1":
        removed_count = drop_cancelled(orders)
        print(f"Đã bỏ {removed_count} đơn hủy. Còn {len(orders)} đơn.")
    elif choice == "2":
        merged_count = merge_duplicates(orders)
        print(f"Đã gộp {merged_count} đơn trùng. Còn {len(orders)} đơn.")
    elif choice == "3":
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    orders = make_orders()

    while True:
        show_menu()
        try:
            choice_text = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print("Đã chốt danh sách đơn. Tạm biệt!")
            break

        try:
            choice = int(choice_text)
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice < 1 or choice > 5:
            print("Lựa chọn không hợp lệ.")
        elif choice == 1:
            show_orders(orders)
        elif choice == 2:
            try:
                code = input("Mã đơn: ")
                amount_text = input("Số tiền: ")
                order = add_order(orders, code, amount_text)
                print(f"Đã nhận đơn {order[0]}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Lỗi: Không nhận được đủ dữ liệu.")
        elif choice == 3:
            try:
                code = input("Mã đơn: ")
                cancelled_count = cancel_order(orders, code)
                print(f"Đã hủy {cancelled_count} đơn.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Lỗi: Không nhận được mã đơn.")
        elif choice == 4:
            try:
                clean_menu(orders)
            except EOFError:
                print("Lựa chọn không hợp lệ.")
        else:
            print("Đã chốt danh sách đơn. Tạm biệt!")
            break


if __name__ == "__main__":
    main()
