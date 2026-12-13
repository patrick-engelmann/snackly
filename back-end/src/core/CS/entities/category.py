from sqlmodel import SQLModel, Fild 

class Category(SQLModel, table=True):
    __table__name = 'category'
    id: int | None = Fild(default=None, primary_key=True)
    name: str