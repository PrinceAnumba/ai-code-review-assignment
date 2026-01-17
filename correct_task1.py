#My proposed solution to task 1

def calculate_average_order_value(orders):
    if not orders:
        return 0.0 # Handle empty order list

    valid_orders = [o for o in orders if o.get("status") != "cancelled"] # Filter out cancelled orders
    
    if not valid_orders:
        return 0.0 # Avoid division by zero if all orders are cancelled

    total = sum(o["amount"] for o in valid_orders)
    return total / len(valid_orders) # Calculate average