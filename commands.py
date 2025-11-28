from cart_store import cart_store
from product_service import fetch_product


def create_cart(user_id: str):
    with cart_store.get_lock(user_id):
        cart_store.get_cart(user_id)  # Tworzy jeśli nie istnieje


def add_product(user_id: str, product_id: str, quantity: int):
    product = fetch_product(product_id)
    if not product:
        print("Produkt nie znaleziony.")
        return
    with cart_store.get_lock(user_id):
        cart = cart_store.get_cart(user_id)
        cart.items[product_id] = cart.items.get(product_id, 0) + quantity


def remove_product(user_id: str, product_id: str):
    with cart_store.get_lock(user_id):
        cart = cart_store.get_cart(user_id)
        if product_id in cart.items:
            del cart.items[product_id]


def finalize_cart(user_id: str):
    with cart_store.get_lock(user_id):
        cart = cart_store.get_cart(user_id)
        cart.finalized = True
