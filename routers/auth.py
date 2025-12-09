# Rotas de autenticação: registro e login de pacientes, médicos e admins
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models import Paciente, Medico, Admin
from schemas import RegisterPaciente, Login, RegisterMedico, RegisterAdmin
from auth_utils import gerar_salt, hash_sha256, criar_token_acesso
from dependencies import obter_db

# Router para endpoints de autenticação
router = APIRouter(prefix="/auth")


# registrar paciente
@router.post("/paciente/register")
def cadastrar_paciente(dados: RegisterPaciente, sessao: Session = Depends(obter_db)):
    if sessao.query(Paciente).filter(Paciente.email == dados.email).first():
        raise HTTPException(409, "Email já existe")
    salt = gerar_salt()
    h = hash_sha256(dados.senha, salt)
    paciente = Paciente(nome=dados.nome, data_nascimento=dados.data_nascimento,
                        cpf=dados.cpf, telefone=dados.telefone, email=dados.email,
                        endereco=dados.endereco, senha_hash=h, salt=salt)
    sessao.add(paciente)
    sessao.commit()
    return {"message": "Paciente cadastrado"}


# login paciente -> retorna token simples
@router.post("/paciente/login")
def login_paciente(dados: Login, sessao: Session = Depends(obter_db)):
    usuario = sessao.query(Paciente).filter(Paciente.email == dados.email).first()
    if not usuario or hash_sha256(dados.senha, usuario.salt) != usuario.senha_hash:
        raise HTTPException(401, "Credenciais inválidas")
    return {"access_token": criar_token_acesso({"id": usuario.id_paciente, "role": "paciente"}), "token_type": "bearer"}


# registrar médico
@router.post("/medico/register")
def cadastrar_medico(dados: RegisterMedico, sessao: Session = Depends(obter_db)):
    if sessao.query(Medico).filter(Medico.email == dados.email).first():
        raise HTTPException(409, "Email já existe")
    salt = gerar_salt()
    h = hash_sha256(dados.senha, salt)
    medico = Medico(nome=dados.nome, crm=dados.crm, especialidade=dados.especialidade,
                    telefone=dados.telefone, email=dados.email, senha_hash=h, salt=salt)
    sessao.add(medico)
    sessao.commit()
    return {"message": "Médico cadastrado"}


# login médico
@router.post("/medico/login")
def login_medico(dados: Login, sessao: Session = Depends(obter_db)):
    usuario = sessao.query(Medico).filter(Medico.email == dados.email).first()
    if not usuario or hash_sha256(dados.senha, usuario.salt) != usuario.senha_hash:
        raise HTTPException(401, "Credenciais inválidas")
    return {"access_token": criar_token_acesso({"id": usuario.id_medico, "role": "medico"}), "token_type": "bearer"}


# registrar admin
@router.post("/admin/register")
def cadastrar_admin(dados: RegisterAdmin, sessao: Session = Depends(obter_db)):
    if sessao.query(Admin).filter(Admin.email == dados.email).first():
        raise HTTPException(409, "Email já existe")
    salt = gerar_salt()
    h = hash_sha256(dados.senha, salt)
    admin = Admin(nome=dados.nome, email=dados.email, senha_hash=h, salt=salt, nivel_acesso=dados.nivel_acesso)
    sessao.add(admin)
    sessao.commit()
    return {"message": "Admin cadastrado"}


# login admin
@router.post("/admin/login")
def login_admin(dados: Login, sessao: Session = Depends(obter_db)):
    usuario = sessao.query(Admin).filter(Admin.email == dados.email).first()
    if not usuario or hash_sha256(dados.senha, usuario.salt) != usuario.senha_hash:
        raise HTTPException(401, "Credenciais inválidas")
    return {"access_token": criar_token_acesso({"id": usuario.id_admin, "role": "admin"}), "token_type": "bearer"}
