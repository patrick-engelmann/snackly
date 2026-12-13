from enum import Enum

class OrderStatus(str, Enum):
    PENDING   = "pending"
    PREPARING = "praparing"
    OUT_FOR_DELIVERED = "out for delivery"
    DELIVERED = "delivered"
    CANCELED =  "canceled"