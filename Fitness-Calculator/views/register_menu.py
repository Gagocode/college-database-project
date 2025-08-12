from utils.utils import clear_console, pause_execution

def show_register_menu():
    clear_console()
    pause_execution(1)
    print("-=-=-=-=-=- Registro de Usuário -=-=-=-=-=-")
    print("Selecione uma opção:")
    print("(1) - Registrar Novo Usuário")
    print("(2) - Voltar ao Menu Principal")

def get_register_choice():
    pause_execution(1)
    choice = input("Digite sua opção: ")
    return choice

def handle_register_choice(choice):
    if choice == '1':
        print("Você escolheu registrar um novo usuário.")
    elif choice == '2':
        print("Voltando ao menu principal...")
    else:
        print("Opção inválida. Tente novamente.")

def get_user_details():
    name = input("Digite seu nome: ")
    age = input("Digite sua idade: ")
    weight = input("Digite seu peso (kg): ")
    height = input("Digite sua altura (cm): ")
    return name, age, height, weight

def show_registration_success(user):
    print("Usuário registrado com sucesso!")
    print(f"Nome: {user.name}")
    print(f"Idade: {user.age}")
    print(f"Altura: {user.height}")
    print(f"Peso: {user.weight}")

def show_invalid_option_message():
    print("Opção inválida. Por favor, tente novamente.")
    pause_execution(2)