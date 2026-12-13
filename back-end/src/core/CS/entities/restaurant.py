from sqlmodel import SQLModel, Field
from datetime import time

class Restaurant(SQLModel, table=True):
    __table__name = 'restaurant'
    id: int | None = Field(primary_kay=True)
    owner_id: int = Field(foreign_ke="users.id")
    name: str 
    description: str
    adress_id: int = Field(foreign_key="adress.id")
    phone: str
    opening_time: time
    closing_time: time