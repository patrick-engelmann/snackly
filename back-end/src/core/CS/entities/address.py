from sqlmodel import SQLModel, Fild

class Adress(SQLModel, table=True):
    __table__name = 'adress'
    id: int | None = Fild(defullt=None, primary_key=True)
    street: str
    number: str
    neighorhood: str 
    city: str
    state: str 
    zip_code: str
    complement: str | None = None
 

