from sqlmodel import SQLModel, Field
from statics.user_role import userRole

class User(SQLModel, table=True):
    __table__name = "users"
    id: int = Field(default=None, primary_key=True)
    name: str
    email: str
    passwor_hash: str 
    role: userRole