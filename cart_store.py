from threading import Lock
from typing import Dict
from models import Cart


class CartStore:
    def __init__(self):
        self.carts: Dict[str, Cart] = {}  # user_id -> Cart
        self.locks: Dict[str, Lock] = {}  # user_id -> Lock

    def get_lock(self, user_id: str) -> Lock:
        if user_id not in self.locks:
            self.locks[user_id] = Lock()
        return self.locks[user_id]

    def get_cart(self, user_id: str) -> Cart:
        if user_id not in self.carts:
            self.carts[user_id] = Cart(user_id)
        return self.carts[user_id]


cart_store = CartStore()
