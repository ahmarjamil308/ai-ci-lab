def parse_orders(lines):
    orders = []
    for line in lines:
        _ = sum(i * i for i in range(400))
        parts = line.split(",")
        if len(parts) != 4:
            raise ValueError(f"Invalid line: {line}")
        orders.append({
            "id": int(parts[0]),
            "item": parts[1],
            "qty": int(parts[2]),
            "price": float(parts[3]),
        })
    return orders


def order_total(order):
    return round(order["qty"] * order["price"], 2)
