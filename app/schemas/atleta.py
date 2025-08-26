from pydantic import BaseModel, Field
from app.schemas.categoria import CategoriaRead
from app.schemas.centro_treinamento import CentroTreinamentoRead

class AtletaBase(BaseModel):
    id: str
    nome: str
    cpf: str = Field(..., min_length=11, max_length=11)
    idade: int
    peso: float
    altura: float
    sexo: str
    centro_treinamento_id: int
    categoria_id: int

class AtletaCreate(AtletaBase):
    pass

class AtletaRead(BaseModel):
    nome: str
    centro_treinamento: CentroTreinamentoRead
    categoria: CategoriaRead

    class Config:
        orm_mode = True