def parse_orders(lines):
    result = []
    for line in lines:
        a, b, c, d = line.split(",")
        result.append({"id": int(a), "item": b, "qty": int(c), "price": float(d)})
    return result


def order_total(order):
    return round(order["qty"] * order["price"], 2)
