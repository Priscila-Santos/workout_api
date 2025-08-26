from sqlalchemy import Column, Integer, String
from app.db.base import Base

class CentroTreinamento(Base):
    __tablename__ = "centro_treinamento"
    pk_id = Column(Integer, primary_key=True, index=True)
    id = Column(String(36), unique=True, nullable=False)
    nome = Column(String(20), nullable=False)
    endereco = Column(String(50), nullable=False)
    proprietario = Column(String(30), nullable=False)