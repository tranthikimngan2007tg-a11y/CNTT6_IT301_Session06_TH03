"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""
import re


SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái "MOI" vào cuối. Lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương"."""
    normalized_code = str(code).strip().upper()
    if re.fullmatch(r"PC[0-9]{4}", normalized_code) is None:
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    normalized_amount = str(amount_text).strip()
    if re.fullmatch(r"[0-9]+", normalized_amount) is None:
        raise ValueError("Số tiền phải là số nguyên dương")

    amount = int(normalized_amount)
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    new_order = [normalized_code, "MOI", amount]
    orders.append(new_order)
    return new_order


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy; không có đơn nào để hủy báo
    ValueError("Không có đơn <MÃ> đang chờ")."""
    normalized_code = str(code).strip().upper()
    cancelled_count = 0
    for order in orders:
        if order[0] == normalized_code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled_count += 1

    if cancelled_count == 0:
        raise ValueError(f"Không có đơn {normalized_code} đang chờ")
    return cancelled_count


def compact(orders):
    """Đưa đơn MOI lên đầu ổn định và trả về (số đơn MOI, số lần gán vào list)."""
    write_index = 0
    assignment_count = 0

    for read_index in range(len(orders)):
        if orders[read_index][1] == "MOI":
            if read_index != write_index:
                # Đổi chỗ để giữ các đơn MOI theo thứ tự mà vẫn giữ các đơn HUY ở cuối.
                orders[write_index], orders[read_index] = (
                    orders[read_index],
                    orders[write_index],
                )
                assignment_count += 2
            write_index += 1

    return write_index, assignment_count


def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (tại chỗ: dồn rồi cắt phần đuôi một lần), trả về số đơn đã bỏ."""
    write_index = 0
    original_length = len(orders)

    for read_index in range(original_length):
        if orders[read_index][1] != "HUY":
            if read_index != write_index:
                orders[write_index] = orders[read_index]
            write_index += 1

    removed_count = original_length - write_index
    del orders[write_index:]
    return removed_count


def merge_duplicates(orders):
    """Gộp các đơn liền nhau có cùng mã (hệ thống gửi trùng): giữ đơn đầu tiên của mỗi nhóm liền nhau. Tại chỗ, một lượt.
    Trả về số đơn đã bỏ."""
    original_length = len(orders)
    if original_length < 2:
        return 0

    write_index = 1
    for read_index in range(1, original_length):
        if orders[read_index][0] != orders[write_index - 1][0]:
            if read_index != write_index:
                orders[write_index] = orders[read_index]
            write_index += 1

    removed_count = original_length - write_index
    del orders[write_index:]
    return removed_count


def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa; không dùng reverse(), [::-1], reversed()."""
    left = 0
    right = len(orders) - 1

    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1
