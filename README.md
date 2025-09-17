
# SupaCRUD – CRUD com Python + Supabase

SupaCRUD é um projeto simples e funcional que implementa operações CRUD (Create, Read, Update, Delete) usando Python e Supabase. Ele serve como base para aplicações que precisam manipular dados em um banco PostgreSQL moderno, com autenticação, segurança e escalabilidade.

---

## 🚀 Tecnologias Utilizadas

- **Python 3.12.3** – linguagem principal
- **Supabase** – backend como serviço baseado em PostgreSQL, utilizado aqui apenas para banco de dados e armazenamento.
- **supabase-py** – cliente oficial para integração com Supabase
- **python-dotenv** – para gerenciamento seguro de variáveis de ambiente
- **venv** – ambiente virtual para isolamento de dependências

---

## 📦 Funcionalidades

- Criar usuários com nome e email
- Listar todos os usuários
- Buscar usuário por ID
- Atualizar nome e email de um usuário
- Deletar usuário por ID
- Validação de campos obrigatórios (nome eemail)
- Conexão segura via `.env`
- Estrutura modular e extensível
⚠️ Observação: o projeto não valida o formato do email nem trata erros de duplicidade explicitamente. Essas melhorias podem ser adicionadas em versões futuras.

---

## 📁 Estrutura do Projeto

```
supa_crud/
├── config.py          # Responsável pela conexão com o Supabase usando as variáveis de ambiente
├── crud.py            # Contém as funções CRUD
├── main.py            # Executa o menu interativo no terminal e chama as funções do CRUD
├── requirements.txt   # Lista as dependências necessárias para rodar o projeto
└── README.md          # Documentação do projeto com instruções de uso e informações técnicas
```
## 🛠️ Como instalar e executar

### 1. Clone o repositório
```
git clone https://github.com/seu-usuario/supa_crud.git
cd supa_crud
```
- Este projeto utiliza um ambiente virtual para gerenciar dependências. Mesmo que o repositório já tenha sido configurado com `venv`, você precisa criar o seu próprio ambiente virtual localmente:

### 2. Crie o ambiente virtual

```
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate      # Windows
```

### 3. Instale as dependências

```
pip install -r requirements.txt
```

### 4. Configure o arquivo .env
⚠️ Este projeto não inclui o arquivo `.env` por motivos de segurança. 
Para executar localmente, crie uma conta no [Supabase](https://supabase.com), gere suas credenciais e configure o `.env` conforme o modelo abaixo:
```
SUPABASE_URL=https://<sua-url>.supabase.co
SUPABASE_KEY=<sua-chave-api>
```
### 5. Execute o projeto

```
python3 main.py
```

## 🧪 Exemplo de uso no terminal
Este projeto é executado diretamente no terminal, sem interface gráfica.  
Abaixo está um exemplo de como o menu interativo aparece:

```
=========== SUPA CRUD ===========
1. Criar Usuário
2. Listar Usuários
3. Buscar Usuário por ID
4. Atualizar Usuário
5. Deletar Usuário
6. Limpar Tela 
7. Sair
```
##  🧪  Exemplo de Saída
Saída gerada após a criação de um novo usuário via terminal:
```
Usuário criado:

    ID: 10
    Nome: José Silva
    Email: silva@gmail.com
    -----------------------
```