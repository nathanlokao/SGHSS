# Antes de qualquer coisa, ative o MySQL. 
# Usuário: root
# Senha: password

# Projeto roda com base no Python 3.10.11. 
# Caso possua a última versão do Python instalada. Instale o Python 3.10.11, utilizando pyenv (powershell) ou GitHub copilot.

# Criação de ambiente virtual:
# Clique no main.py e execute o terminal (powershell): py -3.10 -m venv .venv

# Ativação do Ambiente Virtual:
# No Windows
# & .\.venv\Scripts\Activate.ps1

# Instalar os utilitários do Projeto.
# pip install -r requirements.txt

# Execute o ambiente localmente:
# uvicorn main:app --reload

# OBSERVAÇÃO
# Caso esteja tendo problemas com .venv, com a versão errada, utilize este comando
# para deletá-lo: Remove-Item -Recurse -Force .venv

