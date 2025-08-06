from utils.utils import pause_execution, clear_console

def show_menu():
    clear_console()
    pause_execution(1)
    print("-=-=-=-=-=- Bem-Vindo a sua Calculadora Fitness -=-=-=-=-=-")
    print("Selecione uma opção:")
    print("(1) - Calcular IMC")
    print("(2) - Calcular Taxa Metabólica Basal")
    print("(3) - Sair")

def get_user_choice():
    pause_execution(1)
    choice = input("Digite sua opção: ")
    return choice

