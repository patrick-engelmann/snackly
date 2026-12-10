from enum import Enum

class OrderStatus(str, enum):
    PENDING   = "pending"
    PREPARING = "praparing"
    OUT_FOR_DELIVERED = "out for delivery"
    DELIVERED = "delivered"
    CANCELED =  "canceled"