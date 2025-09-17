from crud import create_user, list_users, get_user_by_id, update_user, delete_user
from time import sleep
import os


def menu():
    while True:
        print("\n=========== SUPA CRUD ===========")
        print("1. Criar Usuário")
        print("2. Listar Usuários")
        print("3. Buscar Usuário por ID")
        print("4. Atualizar Usuário")
        print("5. Deletar Usuário")
        print("6. Limpar Tela")
        print("7. Sair")
        op = input("Escolha um opção: ")

        if op == "1":
            nome = input("Nome: ")
            email = input("Email: ")
            create_user(nome, email)
            sleep(2)
        elif op == "2":
            os.system('cls' if os.name == 'nt' else 'clear')
            list_users()
        elif op == "3":
            os.system('cls' if os.name == 'nt' else 'clear')
            id = input("ID do usuário: ")
            get_user_by_id(id)
        elif op == "4":
            os.system('cls' if os.name == 'nt' else 'clear')
            id = input("ID do usuário: ")
            nome = input("Nome: ")
            email = input("Email: ")
            update_user(id, nome, email)
        elif op == "5":
            os.system('cls' if os.name == 'nt' else 'clear')
            id = input("ID do usuário: ")
            delete_user(id)
        elif op == "6":
            os.system('cls' if os.name == 'nt' else 'clear')
        elif op == "7":
            print("Saindo...")
            sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear')
            break


menu()
