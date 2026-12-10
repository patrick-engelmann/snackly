from sqlmodel import SQLModel, Fild
from datetime import time

class Restaurant(SQLModel, table=True):
    id: int | None = Fild(default=None, primary_kay=True)
    owner_id: int | None  = Fild(default=None, foreign_ke="user.id")
    name: str 
    description: str
    adress_id: int | None = Fild(default=None, foreign_key="adress.id")
    phone: str
    opening_time: time
    closing_time: time