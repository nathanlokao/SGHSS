#!/usr/bin/env python3
import mysql.connector, os

DB_USER=os.getenv("DB_USER","root")
DB_PASS=os.getenv("DB_PASS","")
DB_HOST=os.getenv("DB_HOST","127.0.0.1")
DB_PORT=os.getenv("DB_PORT","3306")
DB_NAME=os.getenv("DB_NAME","sg_hospital")

sql=f"""
CREATE DATABASE IF NOT EXISTS {DB_NAME};
USE {DB_NAME};
CREATE TABLE IF NOT EXISTS paciente (
 id_paciente INT AUTO_INCREMENT PRIMARY KEY,
 nome VARCHAR(120) NOT NULL,
 data_nascimento DATE,
 cpf VARCHAR(14) UNIQUE,
 telefone VARCHAR(20),
 email VARCHAR(120) UNIQUE NOT NULL,
 endereco TEXT,
 senha_hash VARCHAR(256) NOT NULL,
 salt VARCHAR(64) NOT NULL,
 criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,
 atualizado_em DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS medico (
 id_medico INT AUTO_INCREMENT PRIMARY KEY,
 nome VARCHAR(120) NOT NULL,
 crm VARCHAR(20) UNIQUE NOT NULL,
 especialidade VARCHAR(120),
 telefone VARCHAR(20),
 email VARCHAR(120) UNIQUE NOT NULL,
 senha_hash VARCHAR(256) NOT NULL,
 salt VARCHAR(64) NOT NULL,
 criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,
 atualizado_em DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS admin (
 id_admin INT AUTO_INCREMENT PRIMARY KEY,
 nome VARCHAR(120) NOT NULL,
 email VARCHAR(120) UNIQUE NOT NULL,
 senha_hash VARCHAR(256) NOT NULL,
 salt VARCHAR(64) NOT NULL,
 nivel_acesso ENUM('geral','financeiro','suprimentos','master') DEFAULT 'geral',
 criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,
 atualizado_em DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS consulta (
 id_consulta INT AUTO_INCREMENT PRIMARY KEY,
 id_paciente INT NOT NULL,
 id_medico INT NOT NULL,
 data_consulta DATETIME NOT NULL,
 tipo ENUM('presencial','telemedicina') NOT NULL,
 status ENUM('agendada','realizada','cancelada') DEFAULT 'agendada',
 anotacoes TEXT,
 created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
 updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
 FOREIGN KEY (id_paciente) REFERENCES paciente(id_paciente),
 FOREIGN KEY (id_medico) REFERENCES medico(id_medico)
);
CREATE TABLE IF NOT EXISTS prontuario (
 id_prontuario INT AUTO_INCREMENT PRIMARY KEY,
 id_consulta INT NOT NULL,
 descricao TEXT NOT NULL,
 prescricao TEXT,
 data_registro DATETIME DEFAULT CURRENT_TIMESTAMP,
 FOREIGN KEY (id_consulta) REFERENCES consulta(id_consulta)
);"""

conn=mysql.connector.connect(host=DB_HOST,user=DB_USER,password=DB_PASS,port=DB_PORT)
cur=conn.cursor()
for stmt in sql.split(";"):
    s=stmt.strip()
    if s: cur.execute(s)
conn.commit()
cur.close(); conn.close()
print("Banco criado com sucesso!")
