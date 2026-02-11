def calculate_average_order_value(orders: list[dict]) -> float:
    total = 0
    count = 0

    for order in orders:
        if order["status"] != "cancelled":
            total += order.get("amount", 0)
            count += 1
    
    if count == 0:
        return 0

    return total / count
