from pydantic import BaseModel

class CategoriaBase(BaseModel):
    uuid: str
    nome: str

class CategoriaCreate(CategoriaBase):
    pass

class CategoriaRead(CategoriaBase):
    pk_id: int

    class Config:
        orm_mode = True