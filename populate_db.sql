-- Script SQL para popular o banco de dados sg_hospital
-- Execute este script após criar as tabelas

-- Limpar dados existentes (opcional)
DELETE FROM prontuario;
DELETE FROM consulta;
DELETE FROM paciente;
DELETE FROM medico;
DELETE FROM admin;

-- ====================================
-- INSERIR ADMINISTRADORES
-- ====================================
INSERT INTO admin (nome, email, senha_hash, salt, nivel_acesso, criado_em, atualizado_em) VALUES
(
    'Administrador Principal',
    'admin@hospital.com',
    '3f4d8e3c2a1b9f7e8c5d6a4b9f2e1c3a5b7d9e1f8c3a5b7d9e1f3a5b7c9d1e',
    'a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6',
    'master',
    NOW(),
    NOW()
),
(
    'Gerenciador de Sistema',
    'gerente@hospital.com',
    '2e3c1f5a7d8b4c9e1f6a3d5b8c1e7a4f9d2c6e8b1a4f7d9c2e5a8b1f4c7e9',
    'p1q2r3s4t5u6v7w8x9y0z1a2b3c4d5e6',
    'geral',
    NOW(),
    NOW()
),
(
    'Supervisor de Operações',
    'supervisor@hospital.com',
    '1a2b3c4d5e6f7g8h9i0j1k2l3m4n5o6p7q8r9s0t1u2v3w4x5y6z7a8b9c0d1e',
    'e1d2c3b4a5z6y7x8w9v0u1t2s3r4q5p6',
    'suprimentos',
    NOW(),
    NOW()
),
(
    'Coordenador de Recursos',
    'coordenador@hospital.com',
    '9z8y7x6w5v4u3t2s1r0q9p8o7n6m5l4k3j2i1h0g9f8e7d6c5b4a3z2y1x0w9',
    'w9x8y7z6a5b4c3d2e1f0g9h8i7j6k5l4',
    'financeiro',
    NOW(),
    NOW()
);

-- ====================================
-- INSERIR MÉDICOS
-- ====================================
INSERT INTO medico (nome, crm, especialidade, telefone, email, senha_hash, salt, criado_em, atualizado_em) VALUES
(
    'Dr. Carlos Silva',
    '12345/SP',
    'Cardiologia',
    '(11) 99999-1111',
    'carlos.silva@hospital.com',
    '4a2f5c8e1b3d7a9f6c2e5b8d1a4f7c9e2b5a8d1f4c7a9e2b5c8d1a4f7b9e',
    'salt001a2b3c4d5e6f7g8h9i0j1k2l3m4',
    NOW(),
    NOW()
),
(
    'Dra. Maria Santos',
    '12346/SP',
    'Dermatologia',
    '(11) 99999-2222',
    'maria.santos@hospital.com',
    '5b3e6d9f2c4e8a1d7f3a6c9e2b5d8a1f4c7b9e2d5a8c1f4b7a9d2c5e8a1b',
    'salt005n6o7p8q9r0s1t2u3v4w5x6y7z8',
    NOW(),
    NOW()
),
(
    'Dr. João Pereira',
    '12347/SP',
    'Pediatria',
    '(11) 99999-3333',
    'joao.pereira@hospital.com',
    '6c4f7e0a3d5f9b2e8d1a4c7f0b3e6a9d2c5f8a1d4g7b0e3f6a9c2e5h8b1d',
    'salt009a8b7c6d5e4f3g2h1i0j9k8l7m6n',
    NOW(),
    NOW()
),
(
    'Dra. Ana Costa',
    '12348/SP',
    'Oftalmologia',
    '(11) 99999-4444',
    'ana.costa@hospital.com',
    '7d5a8f1b4e6c0f3a8d2b5e9c1f4a7d0b3e6f9a2c5d8a1e4f7b0c3d6e9f2a',
    'salt013o2p1q0r9s8t7u6v5w4x3y2z1a0',
    NOW(),
    NOW()
),
(
    'Dr. Roberto Mendes',
    '12349/SP',
    'Cirurgia Geral',
    '(11) 99999-5555',
    'roberto.mendes@hospital.com',
    '8e6a9c1d4f7b0e3a6d9c2f5a8e1b4c7f0a3d6e9b2c5f8a1d4e7a0b3c6d9e',
    'salt017m1n2o3p4q5r6s7t8u9v0w1x2y3z',
    NOW(),
    NOW()
),
(
    'Dra. Patricia Oliveira',
    '12350/SP',
    'Ginecologia',
    '(11) 99999-6666',
    'patricia.oliveira@hospital.com',
    '9f7b0c3e6a9d2f5c8a1e4b7a0d3f6c9e2b5a8d1c4f7a0b3e6f9a2d5c8a1e',
    'salt021z4a3b2c1d0e9f8g7h6i5j4k3l2m',
    NOW(),
    NOW()
),
(
    'Dr. Fernando Costa',
    '12351/SP',
    'Neurologia',
    '(11) 99999-7777',
    'fernando.costa@hospital.com',
    '0a8e1f4b7c0d3a6e9f2c5d8a1f4b7c0d3e6f9a2b5c8d1e4f7a0b3c6d9e2f',
    'salt025n1o0p9q8r7s6t5u4v3w2x1y0z9',
    NOW(),
    NOW()
),
(
    'Dra. Juliana Rocha',
    '12352/SP',
    'Psiquiatria',
    '(11) 99999-8888',
    'juliana.rocha@hospital.com',
    '1b9c2d5e8f1a4b7c0d3e6f9a2b5c8d1e4f7a0b3c6d9e2f5a8b1c4d7e0f3a6',
    'salt029m3n2o1p0q9r8s7t6u5v4w3x2y1',
    NOW(),
    NOW()
),
(
    'Dr. Rafael Gomes',
    '12353/SP',
    'Ortopedia',
    '(11) 99999-9999',
    'rafael.gomes@hospital.com',
    '2c0d3f6a9e2b5d8c1f4a7b0e3f6a9d2c5e8a1f4b7c0d3e6f9a2b5c8d1e4f',
    'salt033z0a1b2c3d4e5f6g7h8i9j0k1l2m',
    NOW(),
    NOW()
);

-- ====================================
-- INSERIR PACIENTES
-- ====================================
INSERT INTO paciente (nome, data_nascimento, cpf, telefone, email, endereco, senha_hash, salt, criado_em, atualizado_em) VALUES
(
    'João da Silva',
    '1980-05-15',
    '123.456.789-10',
    '(11) 98888-1111',
    'joao.silva@email.com',
    'Rua A, 123, São Paulo, SP',
    '8e6b9c2d5a0f3c8e1b4f7a0d3c6f9a2e5b8d1a4c7f0b3e6a9c2d5f8a1b4e',
    'salt017b0c9d8e7f6g5h4i3j2k1l0m9n8o7',
    NOW(),
    NOW()
),
(
    'Maria Oliveira',
    '1990-08-22',
    '123.456.789-11',
    '(11) 98888-2222',
    'maria.oliveira@email.com',
    'Rua B, 456, São Paulo, SP',
    '9f7c0d3e6b1a4f8c2e5b9d1a4f7c0b3e6f9a2d5c8a1f4b7e0c3d6a9e2b5c',
    'salt021p8q7r6s5t4u3v2w1x0y9z8a7b6c',
    NOW(),
    NOW()
),
(
    'Pedro Gomes',
    '1975-03-10',
    '123.456.789-12',
    '(11) 98888-3333',
    'pedro.gomes@email.com',
    'Rua C, 789, São Paulo, SP',
    '0a8d1e4f7b2c5a9e1d4g7a0c3f6b9d2e5a8c1f4d7a0b3e6c9f2a5b8d1e4f',
    'salt025d5e4f3g2h1i0j9k8l7m6n5o4p3q2',
    NOW(),
    NOW()
),
(
    'Ana Martins',
    '2000-11-05',
    '123.456.789-13',
    '(11) 98888-4444',
    'ana.martins@email.com',
    'Rua D, 321, São Paulo, SP',
    '1b9e2f5a8c1d4g7b0e3f6a9d2c5e8a1f4b7c0d3e6f9a2b5c8d1e4a7b0c3d',
    'salt029r2s1t0u9v8w7x6y5z4a3b2c1d0e',
    NOW(),
    NOW()
),
(
    'Lucas Ferreira',
    '1988-07-18',
    '123.456.789-14',
    '(11) 98888-5555',
    'lucas.ferreira@email.com',
    'Rua E, 654, São Paulo, SP',
    '2c0f3a6d9e1b4c7f0a3d6e9b2c5f8a1d4e7a0b3c6d9e2f5a8b1c4d7e0f3a',
    'salt033f1g0h9i8j7k6l5m4n3o2p1q0r9s8',
    NOW(),
    NOW()
),
(
    'Beatriz Santos',
    '1995-02-28',
    '123.456.789-15',
    '(11) 98888-6666',
    'beatriz.santos@email.com',
    'Avenida Paulista, 1000, São Paulo, SP',
    '3d1e2f5a8b0c4d7e0f3a6b9d2e5f8a1c4d7b0e3f6a9c2d5e8a1f4b7c0d3e',
    'salt037g3h2i1j0k9l8m7n6o5p4q3r2s1t',
    NOW(),
    NOW()
),
(
    'Carlos Mendes',
    '1985-09-12',
    '123.456.789-16',
    '(11) 98888-7777',
    'carlos.mendes@email.com',
    'Rua Augusta, 2500, São Paulo, SP',
    '4e2f3a6d9c1e4b7a0d3e6f9a2c5d8a1f4b7e0c3d6f9a2b5c8d1e4a7b0c3d',
    'salt041h4i3j2k1l0m9n8o7p6q5r4s3t2u',
    NOW(),
    NOW()
),
(
    'Fernanda Rocha',
    '1992-11-30',
    '123.456.789-17',
    '(11) 98888-8888',
    'fernanda.rocha@email.com',
    'Rua Oscar Freire, 500, São Paulo, SP',
    '5f3a4d7c0e3b6a9d2f5c8a1e4b7f0c3d6e9a2b5c8d1f4a7b0e3c6d9f2a5b',
    'salt045i5j4k3l2m1n0o9p8q7r6s5t4u3v',
    NOW(),
    NOW()
),
(
    'Ricardo Alves',
    '1978-06-20',
    '123.456.789-18',
    '(11) 98888-9999',
    'ricardo.alves@email.com',
    'Rua Haddock Lobo, 300, São Paulo, SP',
    '6a4b5e8f1c4d7a0b3e6f9c2d5e8a1f4b7c0d3e6f9a2b5c8d1e4f7a0b3c6d',
    'salt049j6k5l4m3n2o1p0q9r8s7t6u5v4w',
    NOW(),
    NOW()
),
(
    'Camila Santos',
    '1997-04-14',
    '123.456.789-19',
    '(11) 98888-0000',
    'camila.santos@email.com',
    'Rua Consolação, 1200, São Paulo, SP',
    '7b5c6f9a2d4e7b0c3f6a9d2e5f8c1a4d7e0f3a6b9c2d5e8f1a4b7c0d3e6f',
    'salt053k7l6m5n4o3p2q1r0s9t8u7v6w5x',
    NOW(),
    NOW()
),
(
    'Thiago Costa',
    '1983-12-08',
    '123.456.789-20',
    '(11) 98888-1010',
    'thiago.costa@email.com',
    'Rua da Paz, 450, São Paulo, SP',
    '8c6d7a0b3e6f9a2c5d8f1b4e7a0d3c6f9a2e5b8c1d4f7a0b3e6f9c2d5e8a',
    'salt057l8m7n6o5p4q3r2s1t0u9v8w7x6y',
    NOW(),
    NOW()
);

-- ====================================
-- INSERIR CONSULTAS
-- ====================================
INSERT INTO consulta (id_paciente, id_medico, data_consulta, tipo, status, anotacoes) VALUES
(
    1,
    1,
    DATE_ADD(NOW(), INTERVAL 5 DAY),
    'presencial',
    'agendada',
    'Consulta de rotina - Acompanhamento cardíaco'
),
(
    2,
    2,
    DATE_ADD(NOW(), INTERVAL 3 DAY),
    'telemedicina',
    'agendada',
    'Consulta dermatológica - Avaliação de manchas'
),
(
    3,
    1,
    DATE_ADD(NOW(), INTERVAL 10 DAY),
    'presencial',
    'agendada',
    'Acompanhamento cardíaco - Exame de rotina'
),
(
    4,
    3,
    DATE_ADD(NOW(), INTERVAL 2 DAY),
    'presencial',
    'agendada',
    'Consulta pediátrica - Vacinação e check-up'
),
(
    5,
    4,
    DATE_SUB(NOW(), INTERVAL 1 DAY),
    'presencial',
    'realizada',
    'Exame oftalmológico completo'
),
(
    6,
    5,
    DATE_ADD(NOW(), INTERVAL 7 DAY),
    'presencial',
    'agendada',
    'Consulta cirúrgica - Avaliação pré-operatória'
),
(
    7,
    6,
    DATE_ADD(NOW(), INTERVAL 4 DAY),
    'telemedicina',
    'agendada',
    'Consulta ginecológica - Rotina anual'
),
(
    8,
    7,
    DATE_ADD(NOW(), INTERVAL 6 DAY),
    'presencial',
    'agendada',
    'Avaliação neurológica - Cefaleia crônica'
),
(
    9,
    8,
    DATE_ADD(NOW(), INTERVAL 8 DAY),
    'presencial',
    'agendada',
    'Consulta ortopédica - Dor nas costas'
),
(
    10,
    1,
    DATE_ADD(NOW(), INTERVAL 12 DAY),
    'presencial',
    'agendada',
    'Acompanhamento pós-tratamento cardíaco'
),
(
    1,
    2,
    DATE_SUB(NOW(), INTERVAL 5 DAY),
    'presencial',
    'realizada',
    'Consulta dermatológica - Tratamento acne'
),
(
    2,
    3,
    DATE_SUB(NOW(), INTERVAL 3 DAY),
    'presencial',
    'realizada',
    'Consulta pediátrica - Febre'
),
(
    3,
    6,
    DATE_SUB(NOW(), INTERVAL 2 DAY),
    'presencial',
    'realizada',
    'Consulta ginecológica - Rotina'
),
(
    4,
    7,
    DATE_SUB(NOW(), INTERVAL 7 DAY),
    'presencial',
    'realizada',
    'Avaliação neurológica - Enxaqueca'
),
(
    5,
    2,
    DATE_ADD(NOW(), INTERVAL 15 DAY),
    'presencial',
    'agendada',
    'Retorno dermatologia - Reavaliação'
);

-- ====================================
-- INSERIR PRONTUÁRIOS
-- ====================================
INSERT INTO prontuario (id_consulta, descricao, prescricao, data_registro) VALUES
(
    5,
    'Paciente apresenta miopia progressiva -3.50 OD e -3.25 OE. Prescrever óculos com lentes específicas. Retina e fundo de olho normais.',
    'Óculos de grau -3.50 para longe, -3.25 OE. Reavaliar a cada 6 meses.',
    NOW()
),
(
    14,
    'Acompanhamento de caso anterior. Pressão arterial controlada em 130/80 mmHg. Peso estável. Paciente refere boa adesão ao tratamento.',
    'Continuar com Losartana 50mg ao dia, uma vez ao dia. Dipirona 500mg se necessário. Dieta hipossódica.',
    NOW()
),
(
    11,
    'Paciente com acne leve no rosto. Pele oleosa. Sem cicatrizes. Recomendado limpeza adequada e protetor solar.',
    'Tretinoína 0.025% à noite. Ácido salicílico 2% duas vezes ao dia. Protetor solar FPS 50+ durante o dia.',
    NOW()
),
(
    12,
    'Criança apresenta febre de 38.5°C há 2 dias. Sem outros sintomas de alarme. Otoscopia normal. Faringe sem hiperemia.',
    'Dipirona 15mg/kg a cada 6 horas. Manter hidratação adequada. Retornar se febre persistir por mais de 3 dias.',
    NOW()
),
(
    13,
    'Consulta ginecológica de rotina. Antecedentes obstétricos: G2P2. Ciclos menstruais regulares. Sem queixa atual. Exame físico normal.',
    'Continuar contraceptivo oral. Exame de Papanicolau realizado. Próxima consulta em 1 ano ou conforme necessário.',
    NOW()
),
(
    4,
    'Paciente com cefaleia tipo tensão frequente. Associado a estresse no trabalho. Sem sinais de alerta. Pressão arterial normal.',
    'Propranolol 40mg ao dia para prevenção. Dipirona 500mg a cada 6 horas conforme necessário. Técnicas de relaxamento.',
    NOW()
),
(
    1,
    'Paciente com histórico familiar de cardiopatia. Pressão arterial elevada (150/95). Frequência cardíaca regular. Ausculta cardiopulmonar normal. Recomendado ECG.',
    'Enalapril 10mg ao dia. Dieta hipossódica. Atividade física leve. ECG de rotina e retorno em 30 dias.',
    NOW()
),
(
    2,
    'Avaliação dermatológica para manchas acastanhadas no dorso das mãos. Sugestivo de lentigos solares. Sem alterações malignas ao exame.',
    'Fotoproteção diária com FPS 70+. Vitamina C sérica noturna. Considerar laser em 6 meses se não houver melhora.',
    NOW()
),
(
    3,
    'Acompanhamento cardíaco. Paciente em pós-infarto há 1 ano. Nega sintomas anginosos. Tolerância ao esforço boa. ECG sem alterações agudas.',
    'Manter Atorvastatina 40mg ao dia, Ácido Acetilsalicílico 100mg ao dia. Enalapril 10mg ao dia. Reabilitação cardíaca.',
    NOW()
),
(
    6,
    'Avaliação pré-operatória para hérnia inguinal. Paciente em bom estado geral. IMC 24. Pressão arterial controlada. Exames complementares normais.',
    'Cirurgia agendada para próxima semana. Jejum 6 horas antes. Suspender anticoagulantes se houver. Antibiótico profilático.',
    NOW()
),
(
    7,
    'Consulta ginecológica telemedicina para rotina anual. Antecedentes: nulípara, ciclos regulares de 28 dias. Sem queixa de dor ou corrimento.',
    'Manter contraceptivo oral. Mamografia de rastreamento se maior que 40 anos. Próxima consulta presencial em 1 ano.',
    NOW()
),
(
    8,
    'Avaliação neurológica para cefaleia crônica diária. Tipo enxaqueca. Piora com estresse. Sem sinais neurológicos de alarme. Fundoscopia normal.',
    'Propranolol 80mg ao dia para prevenção. Paracetamol 500mg para crises agudas. Yoga e técnicas de relaxamento. Reavaliar em 4 semanas.',
    NOW()
),
(
    9,
    'Consulta ortopédica para dor nas costas crônica. Irradiação para perna esquerda. Postura inadequada no trabalho. Ressonância sem hérnia de disco.',
    'Fisioterapia 2x/semana. Ibuprofeno 400mg a cada 8 horas. Melhoria postural. Almofada cervical adequada durante dormir.',
    NOW()
),
(
    10,
    'Acompanhamento pós-angioplastia cardíaca. Paciente bem disposto. Sem queixa de dor no peito. Tolerância ao esforço boa. ECG estável.',
    'Continuar dupla antiagregação plaquetária por mais 12 meses. Atorvastatina 40mg. Teste de esforço em 3 meses.',
    NOW()
),
(
    15,
    'Reavaliaço após 1 mês de tratamento para acne. Melhora significativa das lesões inflamatórias. Pele menos oleosa. Sem efeitos colaterais relatados.',
    'Continuar Tretinoína reduzindo frequência para 3x/semana. Ácido salicílico conforme necessário. Aumentar protetor solar.',
    NOW()
);

-- ====================================
-- CONFIRMAÇÃO
-- ====================================
SELECT 'Banco de dados populado com sucesso!' AS Mensagem;
SELECT COUNT(*) AS Total_Admins FROM admin;
SELECT COUNT(*) AS Total_Medicos FROM medico;
SELECT COUNT(*) AS Total_Pacientes FROM paciente;
SELECT COUNT(*) AS Total_Consultas FROM consulta;
SELECT COUNT(*) AS Total_Prontuarios FROM prontuario;
