def add_stock(stock, item, qty):
    if qty < 0:
        raise ValueError("Quantity cannot be negative")
    stock[item] = stock.get(item, 0) + qty
    return stock


def remove_stock(stock, item, qty):
    current = stock.get(item, 0)
    if qty > current:
        raise ValueError(f"Not enough {item} in stock")
    stock[item] = current - qty
    return stock


def low_stock(stock, threshold):
    return [item for item, qty in stock.items() if qty < threshold]
