from cart_store import cart_store
from product_service import fetch_product


def view_cart(user_id: str):
    with cart_store.get_lock(user_id):
        cart = cart_store.get_cart(user_id)
        total = 0
        items = []
        for pid, qty in cart.items.items():
            product = fetch_product(pid)
            if product:
                value = product.price * qty
                items.append({
                    "product_id": pid,
                    "name": product.name,
                    "price": product.price,
                    "quantity": qty,
                    "total": value
                })
                total += value
        return {
            "user_id": user_id,
            "items": items,
            "total_value": total,
            "finalized": cart.finalized
        }
