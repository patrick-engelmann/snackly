from sqlmodel import SQLModel, Fild 

class Category(SQLModel, table=True):
    id: int | None = Fild(default=None, primary_key=True)
    name: str