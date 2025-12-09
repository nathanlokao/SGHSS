# Funções auxiliares para autenticação e geração de tokens JWT
import hashlib, secrets, os
from jose import jwt
from datetime import datetime, timedelta

# Chave secreta para assinar tokens JWT
CHAVE_SECRETA = os.getenv("JWT_SECRET", "change_me")
ALGORITMO = "HS256"
HORAS_EXPIRACAO = 8


def gerar_salt():
    return secrets.token_hex(16)


def hash_sha256(senha, salt):
    # hash simples com salt
    return hashlib.sha256(salt.encode() + senha.encode()).hexdigest()


def criar_token_acesso(dados):
    to_encode = dados.copy()
    to_encode["exp"] = datetime.utcnow() + timedelta(hours=HORAS_EXPIRACAO)
    return jwt.encode(to_encode, CHAVE_SECRETA, algorithm=ALGORITMO)


def decodificar_token_acesso(token):
    try:
        return jwt.decode(token, CHAVE_SECRETA, algorithms=[ALGORITMO])
    except Exception:
        return None
