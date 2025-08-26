from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from fastapi_pagination import Page, paginate
from app.db.session import get_session
from app.models.atleta import Atleta
from app.schemas.atleta import AtletaCreate, AtletaRead

router = APIRouter(prefix="/athletes", tags=["Atletas"])

@router.post("", response_model=AtletaRead)
async def create_atleta(atleta: AtletaCreate, db: AsyncSession = Depends(get_session)):
    db_atleta = Atleta(**atleta.dict())
    db.add(db_atleta)
    await db.commit()
    await db.refresh(db_atleta)
    return db_atleta

@router.get("", response_model=Page[AtletaRead])
async def list_atletas(
    nome: str | None = Query(None),
    cpf: str | None = Query(None),
    db: AsyncSession = Depends(get_session)
):
    query = select(Atleta).options(
        # eager load
        Atleta.centro_treinamento, Atleta.categoria
    )
    if nome:
        query = query.filter(Atleta.nome.ilike(f"%{nome}%"))
    if cpf:
        query = query.filter(Atleta.cpf == cpf)

    result = await db.execute(query)
    atletas = result.scalars().all()
    return paginate(atletas)