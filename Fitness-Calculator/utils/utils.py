
def pause_execution(segundos):
    import time
    time.sleep(segundos)

def clear_console():
    import os
    os.system('cls' if os.name == 'nt' else 'clear')
