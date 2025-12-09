# Modelos de banco de dados usando SQLAlchemy ORM
from sqlalchemy import Column, Integer, String, Date, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base

# Tabela de Pacientes
class Paciente(Base):
    __tablename__ = 'paciente'
    id_paciente = Column(Integer, primary_key=True, index=True)
    nome = Column(String(120), nullable=False)
    data_nascimento = Column(Date)
    cpf = Column(String(14), unique=True)
    telefone = Column(String(20))
    email = Column(String(120), unique=True, nullable=False)
    endereco = Column(Text)
    senha_hash = Column(String(256), nullable=False)
    salt = Column(String(64), nullable=False)
    criado_em = Column(DateTime, default=func.now())
    atualizado_em = Column(DateTime, default=func.now(), onupdate=func.now())
    consultas = relationship("Consulta", back_populates="paciente")

class Medico(Base):
    __tablename__ = 'medico'
    id_medico = Column(Integer, primary_key=True, index=True)
    nome = Column(String(120), nullable=False)
    crm = Column(String(20), unique=True, nullable=False)
    especialidade = Column(String(120))
    telefone = Column(String(20))
    email = Column(String(120), unique=True, nullable=False)
    senha_hash = Column(String(256), nullable=False)
    salt = Column(String(64), nullable=False)
    criado_em = Column(DateTime, default=func.now())
    atualizado_em = Column(DateTime, default=func.now(), onupdate=func.now())
    consultas = relationship("Consulta", back_populates="medico")

class Admin(Base):
    __tablename__ = 'admin'
    id_admin = Column(Integer, primary_key=True, index=True)
    nome = Column(String(120), nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    senha_hash = Column(String(256), nullable=False)
    salt = Column(String(64), nullable=False)
    nivel_acesso = Column(String(50), default='geral')
    criado_em = Column(DateTime, default=func.now())
    atualizado_em = Column(DateTime, default=func.now(), onupdate=func.now())

class Consulta(Base):
    __tablename__ = 'consulta'
    id_consulta = Column(Integer, primary_key=True, index=True)
    id_paciente = Column(Integer, ForeignKey('paciente.id_paciente', ondelete='CASCADE'))
    id_medico = Column(Integer, ForeignKey('medico.id_medico', ondelete='CASCADE'))
    data_consulta = Column(DateTime, nullable=False)
    tipo = Column(String(50), nullable=False)
    status = Column(String(50), default='agendada')
    anotacoes = Column(Text)
    criado_em = Column(DateTime, default=func.now())
    atualizado_em = Column(DateTime, default=func.now(), onupdate=func.now())

    paciente = relationship("Paciente", back_populates="consultas")
    medico = relationship("Medico", back_populates="consultas")
    prontuarios = relationship("Prontuario", back_populates="consulta")

class Prontuario(Base):
    __tablename__ = 'prontuario'
    id_prontuario = Column(Integer, primary_key=True, index=True)
    id_consulta = Column(Integer, ForeignKey('consulta.id_consulta', ondelete='CASCADE'))
    descricao = Column(Text, nullable=False)
    prescricao = Column(Text)
    data_registro = Column(DateTime, default=func.now())
    consulta = relationship("Consulta", back_populates="prontuarios")
