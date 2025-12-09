# Aplicação principal FastAPI para o Sistema de Gerenciamento de Hospital
from fastapi import FastAPI
from database import engine, Base
from routers import auth, api
import uvicorn

# Cria as tabelas no banco de dados se não existirem
Base.metadata.create_all(bind=engine)

# Cria a aplicação FastAPI
app = FastAPI(title="SGHSS")

app.include_router(auth.router)
app.include_router(api.router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
