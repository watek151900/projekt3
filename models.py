from dataclasses import dataclass, field
from typing import Dict


@dataclass
class Product:
    product_id: str
    name: str
    price: float


@dataclass
class Cart:
    user_id: str
    items: Dict[str, int] = field(
        default_factory=dict)  # product_id -> quantity
    finalized: bool = False
