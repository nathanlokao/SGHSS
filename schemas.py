# Schemas Pydantic para validação de dados das requisições
from pydantic import BaseModel
from datetime import datetime, date

# Schema para resposta de token JWT
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class RegisterPaciente(BaseModel):
    nome: str
    data_nascimento: date = None
    cpf: str = None
    telefone: str = None
    email: str
    endereco: str = None
    senha: str


class Login(BaseModel):
    email: str
    senha: str


class RegisterMedico(BaseModel):
    nome: str
    crm: str
    especialidade: str = None
    telefone: str = None
    email: str
    senha: str


class RegisterAdmin(BaseModel):
    nome: str
    email: str
    senha: str
    nivel_acesso: str = "geral"


class ConsultaCreate(BaseModel):
    id_medico: int
    data_consulta: datetime
    tipo: str = "presencial"
    anotacoes: str = None


class ProntuarioCreate(BaseModel):
    id_consulta: int
    descricao: str
    prescricao: str = None
