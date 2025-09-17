import os
from dotenv import load_dotenv
from config import create_client

# Carrega variáveis de ambiente do arquivo .env
load_dotenv()

# Recupera a URL e a chave do Supabase do arquivo .env
url: str = os.getenv("SUPABASE_URL")
key: str = os.getenv("SUPABASE_KEY")

# Criar o cliente e os argumento corretos
client = create_client(url, key)


# Insere usuários no banco
def create_user(nome, email):
    if not nome.strip() or not email.strip():
        print("Nome e email são obrigatórios.")
        return
    data = {"nome": nome, "email": email}
    response = client.table("users").insert(data).execute()

    user = response.data[0]
    print("\nUsuário criado:")
    print(f"""
    ID: {user["id"]}
    Nome: {user["nome"]}
    Email: {user["email"]}
    ----------------------
    """)


# Lista todos os usuários
def list_users():
    response = client.table("users").select("*").execute()

    if not response.data:
        print("Nenhum usuário encontrado.")
        return

    print("\nLista de Usuários:")
    for user in response.data:
        print(f"""
        ID: {user["id"]}
        Nome: {user["nome"]}
        Email: {user["email"]}
        ---------------------------
        """)


# Llista usuário por ID
def get_user_by_id(id):
    response = client.table("users").select(
        "id, nome, email").eq("id", id).execute()

    if not response.data:
        print("Usuário não existe")
        return

    print("\nUsuário por ID:")
    for user in response.data:
        print(f"""
        ID: {user["id"]}
        Nome: {user["nome"]}
        Email: {user["email"]}
        ---------------------------
        """)


# Atualiza usuário por id
def update_user(id, nome, email):
    response = client.table("users").update(
        {"nome": nome, "email": email}).eq("id", id).execute()

    if not response.data:
        print("Usuário não existe")
        return

    print("\nUsuário atualizado:")
    for user in response.data:
        print(f"""
        ID: {user["id"]}
        Nome: {user["nome"]}
        Email: {user["email"]}
        ---------------------------
        """)


# Deleta usuário por ID
def delete_user(id):
    response = client.table("users").delete().eq("id", id).execute()

    if not response.data:
        print("Usuário não existe")
        return

    user = response.data[0]
    print("Usuário deletado:")
    print(f"""
    ID: {user["id"]}
    Nome: {user["nome"]}
    Email: {user["email"]}
    ---------------------------
    """)
