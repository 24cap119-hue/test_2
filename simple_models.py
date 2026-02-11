

from dataclasses import dataclass


@dataclass
class Order:
    """Order object"""
    order_id: str
    chemical: str
    quantity: int
    hazard: str
    approval: str
    status: str
