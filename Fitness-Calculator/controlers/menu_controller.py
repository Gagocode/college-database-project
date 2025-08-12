from views.register_menu import show_register_menu, get_register_choice, get_user_details, show_registration_success, show_invalid_option_message
from utils.utils import pause_execution, clear_console
from modules.user import User

def register_user_flow():
    while True:
        show_register_menu()
        choice = get_register_choice()
        if choice == '1':
            name, age, height, height = get_user_details()
            user = User(name, age, height, height)  # Return data as a User object
            show_registration_success(user)
            pause_execution(2)
            return user
        elif choice == '2':
            break
        else:
            show_invalid_option_message()
            pause_execution(2)
