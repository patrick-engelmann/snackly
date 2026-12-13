from enum import Enum 

class userRole(str, Enum):
    CUSTOMER = "Customer"
RESTAURANT_OWNER = "Restaurant Owner"
COURIER = "Currier"
ADMIN = "Admin"