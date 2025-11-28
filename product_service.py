import requests
from models import Product

# Symulacja serwisu produktowego


def fetch_product(product_id: str) -> Product:
    products = {
        "1": Product("1", "Laptop", 3000),
        "2": Product("2", "Myszka", 100),
        "3": Product("3", "Monitor", 1200)
    }
    return products.get(product_id)
