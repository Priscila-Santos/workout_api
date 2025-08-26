from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

from fastapi_pagination import add_pagination
from app.routers import atleta, categoria, centro_treinamento

app = FastAPI(title="WorkoutAPI")

@app.exception_handler(IntegrityError)
async def integrity_exception_handler(request: Request, exc: IntegrityError):
    msg = str(exc.orig)
    if "uq_atleta_cpf" in msg:
        cpf = request.query_params.get("cpf") or "desconhecido"
        return JSONResponse(
            status_code=303,
            content={"detail": f"Já existe um atleta cadastrado com o cpf: {cpf}"}
        )
    return JSONResponse(status_code=400, content={"detail": msg})

app.include_router(atleta.router)
app.include_router(categoria.router)
app.include_router(centro_treinamento.router)

add_pagination(app)