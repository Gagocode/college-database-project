from views.menu import show_menu, get_user_choice 
from utils.utils import pause_execution, clear_console

def initialize_menu():
    show_menu()
    choice = get_user_choice()

    if(choice == "1"):
        print("Você escolheu calcular o IMC.")
        # Aqui você chamaria a função para calcular o IMC
    elif(choice == "2"):
        print("Você escolheu calcular a Taxa Metabólica Basal.")
        # Aqui você chamaria a função para calcular a TMB
    elif(choice == "3"):
        print("Saindo do programa. Até logo!")
    else:
        print("Opção inválida. Por favor, tente novamente.")
        initialize_menu()
