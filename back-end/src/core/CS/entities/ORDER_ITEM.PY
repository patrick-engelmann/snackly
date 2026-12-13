from sqlmodel import SQLModel, Field
from decimal import Decimal 

class OrdeItem(SQLModel, table=True):
    __table__name = 'order_item'
    id: int = Field(primary_key=True)
    menu_item_id: int = Field(foreign_key="menuitem.id")
    order_id: int = Field(foreign_key="order..id")
    quantity: int 
    unit_price: Decimal
    