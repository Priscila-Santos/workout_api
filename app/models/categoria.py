from sqlalchemy import Column, Integer, String
from app.db.base import Base

class Categoria(Base):
    __tablename__ = "categoria"
    pk_id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String(36), unique=True, nullable=False)
    nome = Column(String(10), nullable=False)