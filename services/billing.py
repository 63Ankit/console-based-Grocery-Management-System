def calculate_total(cart, item_data):
    try:
        total = 0
        for item_id, qty in cart.items.items():
            for item in item_data:
                if item[0] == item_id:
                    total += item[2] * qty
        return total
    except Exception as e:
        print(f"Billing error: {e}")
        return 0
