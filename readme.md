# ProjONE - Cadastro de Clientes
#Code by MetaPython
#Equipe: Hendel & MetaPython
#Data: 16/12/2026
#Status: ✅ CRUD + Validação + CEP + Tela Tkinter funcionando no Windows 1607

> Projeto em camadas para aprender Python + MySQL + Tkinter do zero, funcionando em Windows antigo (1607).

---

## 1. O que o projeto faz?

- Cadastra clientes com nome, CPF, CEP, endereço, telefone, celular e e-mail
- Valida CPF (regra da Receita Federal) e E-mail (Regex) antes de salvar
- Busca endereço automático pelo CEP usando a API ViaCEP
- Lista, Edita e Exclui (exclusão lógica) clientes
- Mostra tudo em uma tela Tkinter
- Salva tudo no MySQL no banco `DbProjOne`, tabela `tbCustomerOne`

---

## 2. Estrutura de pastas

ProjONE/
├── .env                  # Senhas e configs - NÃO vai para o Git
├── requirements.txt      # Bibliotecas do projeto
├── connection.py         # Conecta no MySQL
├── app.py                # Abre a janela Tkinter
├── main.py               # Teste antigo no terminal
├── README.md             # Este arquivo
├── model/
│   └── customer.py       # Molde do Cliente
├── dao/
│   └── customer_dao.py   # Fala com o banco (CRUD)
├── service/
│   └── validators.py     # Valida CPF, Email e busca CEP
└── view/
    └── customer_view.py  # Tela bonita (Tkinter)

Regra de ouro da equipe:
> View nunca fala SQL. DAO nunca valida CPF. Service nunca abre janela. Model nunca conecta no banco.

---

## 3. Passo a Passo - Fazer funcionar no Windows 1607

### 3.1. Por que o 1607 é diferente?

O Windows 1607 é de 2016. Ele NÃO roda Python 3.11+ e nem MySQL 8.4+. Dá erro de DLL e API-MS-WIN.

Versões que FUNCIONAM no 1607:

| Programa | Versão que FUNCIONA | Versão que NÃO funciona |
| :--- | :--- | :--- |
| Python | 3.8.10 | 3.11+ |
| MySQL | 8.0.36 ou 5.7 | 8.4+ |
| mysql-connector | 8.0.33 | 9.x |
| requests | 2.31.0 | 2.32+ |

### 3.2. Instalar o Python certo

1. Baixa Python 3.8.10 - Windows x86-64 executable installer
2. Marca as 2 caixas: `Add Python 3.8 to PATH` e `py launcher`
3. Clica em Install Now
4. Confere:
```powershell
python --version
# Tem que aparecer: Python 3.8.10

Se aparecer python não é reconhecido, é porque esqueceu o Add to PATH. Reinstala marcando a caixa.

3.3. Instalar o MySQL certo
Baixa MySQL Installer 8.0.36
Escolhe Server Only ou Developer Default
Senha do root: hendel123
Deixa marcado Configure MySQL Server as a Windows Service
Confere se está rodando:

net start MySQL80

Se der erro de Visual C++ 2019, instala antes o Microsoft Visual C++ Redistributable 2015-2019 x64.

3.4. Criar o banco e a tabela
No MySQL Workbench ou MySQL Command Line Client:

CREATE DATABASE IF NOT EXISTS DbProjOne;
USE DbProjOne;

CREATE TABLE IF NOT EXISTS tbCustomerOne (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cpf VARCHAR(14) NOT NULL,
    cep VARCHAR(9),
    logradouro VARCHAR(100),
    numero VARCHAR(10),
    complemento VARCHAR(50),
    bairro VARCHAR(50),
    cidade VARCHAR(50),
    uf VARCHAR(2),
    telefone_fixo VARCHAR(15),
    celular VARCHAR(15),
    email VARCHAR(100),
    ativo TINYINT DEFAULT 1
);

3.5. Criar as pastas CERTAS - ATENÇÃO AO ERRO DO ni
NUNCA use ni dao\__init__.py no Windows. Ele cria uma PASTA chamada **init**.py e dá ModuleNotFoundError.

Faça assim no terminal por fora:
cd C:\Users\hendel\Desktop\HFolder\PyTech
mkdir ProjONE
cd ProjONE
mkdir dao
mkdir model
mkdir service
mkdir view
echo. > dao\__init__.py
echo. > model\__init__.py
echo. > service\__init__.py
echo. > view\__init__.py

Como conferir se está certo:

dir dao
Tem que aparecer SEM <DIR> na frente:
__init__.py  <- certo, é arquivo
<DIR> __init__.py <- ERRADO, é pasta!

Se estiver errado, conserta:

rmdir /s /q dao\__init__.py
echo. > dao\__init__.py
Crie os arquivos .py SEMPRE pelo VS Code: clica com botão direito EM CIMA DA PASTA > New File > digita o nome. Se criar sem clicar na pasta, o arquivo vai para a raiz e dá erro.

3.6. Criar o ambiente virtual
python -m venv .venv
.venv\Scripts\activate

Tem que aparecer (.venv) no começo da linha.

Se der erro execução de scripts desabilitada, roda uma vez como Administrador:

Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned

3.7. Instalar as bibliotecas com versão travada
Crie o requirements.txt:

mysql-connector-python==8.0.33
requests==2.31.0
python-dotenv==1.0.1

Instale:

pip install -r requirements.txt
pip list

3.8. Criar o .env
Na raiz do ProjONE, arquivo .env:
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=hendel123
DB_NAME=DbProjOne

3.9. Testar na ordem certa
python main.py
# Tem que aparecer: Conectou!

python teste_inserir.py
# CPF válido? True / Email válido? True / Cliente inserido com ID: 1

python teste_atualizar_excluir.py
# Tem que aparecer Hendel ATUALIZADO e depois 0 registros ativos

python app.py
# Tem que abrir a janela ProjOne - Cadastro de Clientes

5. Tabela de erros que já resolvemos
Erro
Causa
Como resolve

ModuleNotFoundError: No module named 'dao.customer_dao'
Pasta dao vazia ou **init**.py virou pasta
dir dao para conferir, rmdir /s /q dao\__init__.py + echo. > dao\__init__.py

ModuleNotFoundError: No module named 'view.customer_view'
Arquivo criado na raiz, não dentro da pasta view
dir /s /b *.py para achar, move customer_view.py view\customer_view.py

python não é reconhecido
Esqueceu Add to PATH
Reinstala Python 3.8.10 marcando a caixa

DLL load failed / API-MS-WIN
Python 3.11+ no Windows 1607
Desinstala e instala Python 3.8.10

Access denied for user 'root'
Senha errada no .env
Confere se a senha no .env é hendel123

Can't connect to MySQL server
Serviço do MySQL parado
net start MySQL80

execução de scripts desabilitada
Windows bloqueou o activate
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned

CEP inválido
Sem internet ou CEP com 7 dígitos
Confere internet e digita 8 dígitos 86010-000

Checklist final
 Python 3.8.10 instalado com PATH
 MySQL 8.0.36 rodando
 Banco DbProjOne + tabela tbCustomerOne criados
 .venv ativado
 requirements.txt com versões travadas instalado
 .env criado
 dir dao, dir model, dir service, dir view sem <DIR> init.py
 python app.py abre a janela
 