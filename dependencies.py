# Dependências do FastAPI para autenticação e acesso ao banco de dados
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from database import SessionLocal
from auth_utils import decodificar_token_acesso
from models import Paciente, Medico, Admin

# Configuração de segurança com Bearer Token
seguranca = HTTPBearer()


def obter_db():
    sessao = SessionLocal()
    try:
        yield sessao
    finally:
        sessao.close()


def obter_token_atual(credentials=Depends(seguranca)):
    token = credentials.credentials
    dados = decodificar_token_acesso(token)
    if not dados:
        raise HTTPException(status_code=401, detail="Token inválido ou expirado")
    return dados


def obter_usuario_atual(db=Depends(obter_db), dados=Depends(obter_token_atual)):
    # espera dados com chaves 'role' e 'id'
    papel = dados.get("role")
    usuario_id = dados.get("id")
    if not papel or not usuario_id:
        raise HTTPException(status_code=401, detail="Token inválido")

    mapa_modelos = {"paciente": Paciente, "medico": Medico, "admin": Admin}
    modelo = mapa_modelos.get(papel)
    if not modelo:
        raise HTTPException(status_code=401, detail="Role desconhecido")

    usuario = db.query(modelo).get(usuario_id)
    if not usuario:
        raise HTTPException(status_code=401, detail="Usuário não encontrado")
    return {"db_user": usuario, "payload": dados}


def exigir_papeis(*papeis):
    def interno(current=Depends(obter_usuario_atual)):
        if current["payload"].get("role") not in papeis:
            raise HTTPException(status_code=403, detail="Acesso negado")
        return current

    return interno
