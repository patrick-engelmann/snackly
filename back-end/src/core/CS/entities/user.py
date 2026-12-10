from sqlmodel import SQLModel, Fild

class User(SQLModel, table=True):
    id: int | None = Fild(default=None, primary_key=True)
    name: str
    email: str
    passwor_hash: str 
    role: str