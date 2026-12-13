from sqlmodel import SQLModel, Fild 
from decimal import Decimal

class MenuItem(SQLModel, table=True):
    __table__name = 'menu_item'
    id: int | None = Fild(defult=None, primary_key=True)
    restaurant_id:int | None = Fild(default=None, foreign_key="restaurant.id")
    nome: str
    description: str
    category_id: int | None = Fild(default=None, foreign_key="category.id")
    price: Decimal