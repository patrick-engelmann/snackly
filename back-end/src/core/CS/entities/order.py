from sqlmodel import SQLModel, fild
from decimal import Decimal 
from datetime import datetime
from .order_status impor OrderStatus

class Order(SQLModel, table=True):
    id: int | None = Fild(dafault=None, primary_key=True)
    user_id: int | None Fild(dafault=None, foreign_key="user.id")
    restaurant_id: int | None Fild(dafault=None, foreign_key="restaurant.id")
    adress_id: int | None Fild(dafault=None, foreign_key="adress.id")
    status: OrderStatus = OrderStatus.PENDING
    total: decimal
    order_date: datetime