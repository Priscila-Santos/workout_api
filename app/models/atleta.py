from sqlalchemy import (
    Column, Integer, String, Float, ForeignKey, UniqueConstraint
)
from sqlalchemy.orm import relationship
from app.db.base import Base

class Atleta(Base):
    __tablename__ = "atleta"
    pk_id = Column(Integer, primary_key=True, index=True)
    id = Column(String(36), unique=True, nullable=False)
    nome = Column(String(50), nullable=False)
    cpf = Column(String(11), unique=True, nullable=False)
    idade = Column(Integer, nullable=False)
    peso = Column(Float(10,2), nullable=False)
    altura = Column(Float(10,2), nullable=False)
    sexo = Column(String(1), nullable=False)

    centro_treinamento_id = Column(Integer, ForeignKey("centro_treinamento.pk_id"))
    categoria_id = Column(Integer, ForeignKey("categoria.pk_id"))

    centro_treinamento = relationship("CentroTreinamento")
    categoria = relationship("Categoria")

    __table_args__ = (
        UniqueConstraint("cpf", name="uq_atleta_cpf"),
    )