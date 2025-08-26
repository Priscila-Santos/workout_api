from pydantic import BaseModel

class CentroTreinamentoBase(BaseModel):
    id: str
    nome: str
    endereco: str
    proprietario: str

class CentroTreinamentoCreate(CentroTreinamentoBase):
    pass

class CentroTreinamentoRead(CentroTreinamentoBase):
    pk_id: int

    class Config:
        orm_mode = True