from sqlmodel import SQLModel, Field
from decimal import Decimal
from datetime import datetime
from statics.order_status import OrderStatus

class Orders(SQLModel, table=True):
    __table__name = 'orders'
    id: int = Field(primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    restaurant_id: int = Field(foreign_key="restaurant.id")
    adress_id: int = Field(foreign_key="adress.id")
    status: OrderStatus = OrderStatus.PENDING,
    total: Decimal
    order_date: datetime