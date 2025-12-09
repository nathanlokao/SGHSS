# Rotas da API: operações com consultas e prontuários
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from dependencies import obter_db, obter_usuario_atual
from schemas import ConsultaCreate, ProntuarioCreate
from models import Consulta, Prontuario

# Router para endpoints da API
router = APIRouter(prefix="/api")

@router.post("/consulta")
def create_consulta(dados: ConsultaCreate, db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # o paciente cria sua consulta
    if atual["payload"]["role"] != "paciente":
        raise HTTPException(403, "Negado")
    paciente = atual["db_user"]
    consulta = Consulta(id_paciente=paciente.id_paciente, id_medico=dados.id_medico,
                        data_consulta=dados.data_consulta, tipo=dados.tipo,
                        anotacoes=dados.anotacoes)
    db.add(consulta)
    db.commit()
    db.refresh(consulta)
    return {"id_consulta": consulta.id_consulta}

@router.get("/consulta/me")
def my_consultas(db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # lista de consultas do paciente logado
    if atual["payload"]["role"] != "paciente":
        raise HTTPException(403, "Negado")
    paciente = atual["db_user"]
    return db.query(Consulta).filter(Consulta.id_paciente == paciente.id_paciente).all()

@router.get("/consulta/medico")
def med_consultas(db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # consultas do médico logado
    if atual["payload"]["role"] != "medico":
        raise HTTPException(403, "Negado")
    medico = atual["db_user"]
    return db.query(Consulta).filter(Consulta.id_medico == medico.id_medico).all()

@router.patch("/consulta/{id}/status")
def upd_status(id: int, status: str, db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # médico ou admin muda status
    papel = atual["payload"]["role"]
    if papel not in ("medico", "admin"):
        raise HTTPException(403, "Negado")
    consulta = db.query(Consulta).get(id)
    if not consulta:
        raise HTTPException(404, "Consulta não encontrada")
    if papel == "medico" and consulta.id_medico != atual["db_user"].id_medico:
        raise HTTPException(403, "Negado")
    consulta.status = status
    db.commit()
    return {"message": "ok"}

@router.post("/prontuario")
def new_pront(dados: ProntuarioCreate, db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # só médico pode criar prontuário
    if atual["payload"]["role"] != "medico":
        raise HTTPException(403, "Negado")
    consulta = db.query(Consulta).get(dados.id_consulta)
    if not consulta:
        raise HTTPException(404, "Consulta não encontrada")
    if consulta.id_medico != atual["db_user"].id_medico:
        raise HTTPException(403, "Negado")
    pront = Prontuario(id_consulta=consulta.id_consulta, descricao=dados.descricao, prescricao=dados.prescricao)
    db.add(pront)
    db.commit()
    db.refresh(pront)
    return {"id_prontuario": pront.id_prontuario}

@router.get("/prontuario/consulta/{id}")
def get_pr(id: int, db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # paciente/medico/admin podem ver conforme regra
    consulta = db.query(Consulta).get(id)
    if not consulta:
        raise HTTPException(404, "Consulta não encontrada")
    papel = atual["payload"]["role"]
    usuario = atual["db_user"]
    if papel == "paciente" and consulta.id_paciente != usuario.id_paciente:
        raise HTTPException(403, "Negado")
    if papel == "medico" and consulta.id_medico != usuario.id_medico:
        raise HTTPException(403, "Negado")
    return db.query(Prontuario).filter(Prontuario.id_consulta == id).all()


# ===== CRUD DE MÉDICOS =====

@router.get("/medicos")
def listar_medicos(db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # admin ou médico podem listar médicos
    papel = atual["payload"]["role"]
    if papel not in ("admin", "medico"):
        raise HTTPException(403, "Negado")
    from models import Medico
    return db.query(Medico).all()


@router.get("/medicos/{id}")
def obter_medico(id: int, db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # obter dados de um médico específico
    from models import Medico
    medico = db.query(Medico).get(id)
    if not medico:
        raise HTTPException(404, "Médico não encontrado")
    return medico


@router.put("/medicos/{id}")
def atualizar_medico(id: int, nome: str = None, especialidade: str = None, telefone: str = None, db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # atualizar dados do médico (admin ou próprio médico)
    papel = atual["payload"]["role"]
    if papel == "medico" and atual["db_user"].id_medico != id:
        raise HTTPException(403, "Você só pode atualizar seus próprios dados")
    if papel not in ("admin", "medico"):
        raise HTTPException(403, "Negado")
    
    from models import Medico
    medico = db.query(Medico).get(id)
    if not medico:
        raise HTTPException(404, "Médico não encontrado")
    
    if nome:
        medico.nome = nome
    if especialidade:
        medico.especialidade = especialidade
    if telefone:
        medico.telefone = telefone
    
    db.commit()
    db.refresh(medico)
    return {"message": "Médico atualizado", "id_medico": medico.id_medico}


@router.delete("/medicos/{id}")
def deletar_medico(id: int, db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # deletar médico (apenas admin)
    if atual["payload"]["role"] != "admin":
        raise HTTPException(403, "Apenas admin pode deletar médicos")
    
    from models import Medico
    medico = db.query(Medico).get(id)
    if not medico:
        raise HTTPException(404, "Médico não encontrado")
    
    db.delete(medico)
    db.commit()
    return {"message": "Médico deletado"}


# ===== CRUD DE PACIENTES =====

@router.get("/pacientes")
def listar_pacientes(db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # admin ou médico podem listar pacientes
    papel = atual["payload"]["role"]
    if papel not in ("admin", "medico"):
        raise HTTPException(403, "Negado")
    from models import Paciente
    return db.query(Paciente).all()


@router.get("/pacientes/{id}")
def obter_paciente(id: int, db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # paciente vê seus dados, médico/admin podem ver de todos
    papel = atual["payload"]["role"]
    from models import Paciente
    paciente = db.query(Paciente).get(id)
    if not paciente:
        raise HTTPException(404, "Paciente não encontrado")
    
    if papel == "paciente" and atual["db_user"].id_paciente != id:
        raise HTTPException(403, "Você só pode ver seus próprios dados")
    
    return paciente


@router.put("/pacientes/{id}")
def atualizar_paciente(id: int, nome: str = None, telefone: str = None, endereco: str = None, db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # atualizar dados do paciente (paciente ou admin)
    papel = atual["payload"]["role"]
    if papel == "paciente" and atual["db_user"].id_paciente != id:
        raise HTTPException(403, "Você só pode atualizar seus próprios dados")
    if papel not in ("admin", "paciente"):
        raise HTTPException(403, "Negado")
    
    from models import Paciente
    paciente = db.query(Paciente).get(id)
    if not paciente:
        raise HTTPException(404, "Paciente não encontrado")
    
    if nome:
        paciente.nome = nome
    if telefone:
        paciente.telefone = telefone
    if endereco:
        paciente.endereco = endereco
    
    db.commit()
    db.refresh(paciente)
    return {"message": "Paciente atualizado", "id_paciente": paciente.id_paciente}


@router.delete("/pacientes/{id}")
def deletar_paciente(id: int, db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # deletar paciente (apenas admin)
    if atual["payload"]["role"] != "admin":
        raise HTTPException(403, "Apenas admin pode deletar pacientes")
    
    from models import Paciente
    paciente = db.query(Paciente).get(id)
    if not paciente:
        raise HTTPException(404, "Paciente não encontrado")
    
    db.delete(paciente)
    db.commit()
    return {"message": "Paciente deletado"}


# ===== CRUD DE ADMINS =====

@router.get("/admins")
def listar_admins(db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # apenas admin pode listar admins
    if atual["payload"]["role"] != "admin":
        raise HTTPException(403, "Apenas admin pode acessar")
    from models import Admin
    return db.query(Admin).all()


@router.get("/admins/{id}")
def obter_admin(id: int, db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # apenas admin pode obter dados de outro admin
    if atual["payload"]["role"] != "admin":
        raise HTTPException(403, "Apenas admin pode acessar")
    from models import Admin
    admin = db.query(Admin).get(id)
    if not admin:
        raise HTTPException(404, "Admin não encontrado")
    return admin


@router.put("/admins/{id}")
def atualizar_admin(id: int, nome: str = None, nivel_acesso: str = None, db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # atualizar dados do admin (apenas admin ou ele mesmo)
    if atual["payload"]["role"] != "admin":
        raise HTTPException(403, "Apenas admin pode atualizar admins")
    
    from models import Admin
    admin = db.query(Admin).get(id)
    if not admin:
        raise HTTPException(404, "Admin não encontrado")
    
    if nome:
        admin.nome = nome
    if nivel_acesso:
        admin.nivel_acesso = nivel_acesso
    
    db.commit()
    db.refresh(admin)
    return {"message": "Admin atualizado", "id_admin": admin.id_admin}


@router.delete("/admins/{id}")
def deletar_admin(id: int, db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # deletar admin (apenas outro admin)
    if atual["payload"]["role"] != "admin":
        raise HTTPException(403, "Apenas admin pode deletar admins")
    
    from models import Admin
    admin = db.query(Admin).get(id)
    if not admin:
        raise HTTPException(404, "Admin não encontrado")
    
    db.delete(admin)
    db.commit()
    return {"message": "Admin deletado"}


# ===== CRUD DE CONSULTAS =====

@router.put("/consulta/{id}")
def atualizar_consulta(id: int, tipo: str = None, anotacoes: str = None, db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # atualizar consulta (paciente ou médico responsável)
    papel = atual["payload"]["role"]
    consulta = db.query(Consulta).get(id)
    if not consulta:
        raise HTTPException(404, "Consulta não encontrada")
    
    if papel == "paciente" and consulta.id_paciente != atual["db_user"].id_paciente:
        raise HTTPException(403, "Negado")
    if papel == "medico" and consulta.id_medico != atual["db_user"].id_medico:
        raise HTTPException(403, "Negado")
    if papel not in ("paciente", "medico", "admin"):
        raise HTTPException(403, "Negado")
    
    if tipo:
        consulta.tipo = tipo
    if anotacoes:
        consulta.anotacoes = anotacoes
    
    db.commit()
    db.refresh(consulta)
    return {"message": "Consulta atualizada", "id_consulta": consulta.id_consulta}


@router.delete("/consulta/{id}")
def deletar_consulta(id: int, db: Session = Depends(obter_db), atual=Depends(obter_usuario_atual)):
    # deletar consulta (médico responsável ou admin)
    papel = atual["payload"]["role"]
    consulta = db.query(Consulta).get(id)
    if not consulta:
        raise HTTPException(404, "Consulta não encontrada")
    
    if papel == "medico" and consulta.id_medico != atual["db_user"].id_medico:
        raise HTTPException(403, "Negado")
    if papel not in ("medico", "admin"):
        raise HTTPException(403, "Apenas médico ou admin pode deletar")
    
    db.delete(consulta)
    db.commit()
    return {"message": "Consulta deletada"}
