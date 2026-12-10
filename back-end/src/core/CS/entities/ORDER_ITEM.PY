from sqlmodel import SQLModel, Field
from decimal import Decimal 

class OrdeItem(SQLModel, table=True):
    id: int | None = Fild(default=None, primary_key=True)
    menu_item_id: int | None = Fild(default=None, foreign_key="menuitem.id")
    order_id: int | None = Fild(default=None, foreign_key="order..id")
    quantity: int 
    unit_price: decimal
    