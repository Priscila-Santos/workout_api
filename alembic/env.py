# alembic/env.py (trecho)
from app.db.base import Base
from app.models import atleta, categoria, centro_treinamento  # apenas para registrar os modelos

target_metadata = Base.metadata