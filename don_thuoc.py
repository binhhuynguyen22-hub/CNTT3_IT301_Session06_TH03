"""Nghiệp vụ danh sách đơn đặt thuốc online Pharmacity."""

import re

SAMPLE = [
    ["PC1001", "MOI", 120000],
    ["PC1002", "HUY", 45000],
    ["PC1003", "MOI", 89000],
    ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1006", "MOI", 310000],
]


def make_orders():
    return [o[:] for o in SAMPLE]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    code = code.strip().upper()

    if re.fullmatch(r"PC\d{4}", code) is None:
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    try:
        amount = int(amount_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số tiền phải là số nguyên dương")

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    order = [code, "MOI", amount]
    orders.append(order)
    return order


def cancel_order(orders, code):
    code = code.strip().upper()
    count = 0

    for order in orders:
        if order[0] == code and order[1] == "MOI":
            order[1] = "HUY"
            count += 1

    if count == 0:
        raise ValueError(f"Không có đơn {code} đang chờ")

    return count


def compact(orders):
    write = 0
    copies = 0

    for read in range(len(orders)):
        if orders[read][1] == "MOI":
            if read != write:
                temp = orders[write]
                orders[write] = orders[read]
                orders[read] = temp
                copies += 2

            write += 1

    return write, copies


def drop_cancelled(orders):
    old_length = len(orders)
    kept, copies = compact(orders)
    removed = old_length - kept

    del orders[kept:]

    return removed


def merge_duplicates(orders):
    if len(orders) == 0:
        return 0

    write = 1

    for read in range(1, len(orders)):
        if orders[read][0] != orders[write - 1][0]:
            if read != write:
                orders[write] = orders[read]

            write += 1

    removed = len(orders) - write
    del orders[write:]

    return removed


def reverse_in_place(orders):
    left = 0
    right = len(orders) - 1

    while left < right:
        temp = orders[left]
        orders[left] = orders[right]
        orders[right] = temp

        left += 1
        right -= 1
    