import os
from colorama import init, Fore, Style

# iniciamos colorama
init(autoreset=True)

def limpiar_pantalla():
    """Limpia la pantalla de la terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')
def imprimir_titulo(texto):
    """Imprime un título en la terminal con formato especial."""
    print(f"\n{Fore.CYAN}{Style.BRIGHT}=== {texto.upper()} ==={Style.RESET_ALL}\n")

def imprimir_error(texto):
        print(f"{Fore.RED}{Style.BRIGHT}ERROR: {texto}{Style.RESET_ALL}")

def imprimir_exito(texto):
    """Imprime un mensaje de éxito en la terminal con formato especial."""
    print(f"{Fore.GREEN}{Style.BRIGHT}ÉXITO: {texto}{Style.RESET_ALL}")

def validar_input_string(prompt):
    """Valida que la entrada del usuario sea un número flotante."""
    while True:
        dato=input(f"{Fore.YELLOW}{prompt}: {Style.RESET_ALL}").strip()
        #producto
        if dato:
            return dato
        imprimir_error("El campo no puede estar vacío.")
        
def validar_input_float(prompt):
    """Valida que la entrada del usuario sea un número flotante."""
    while True:
        try:
            dato = float(input(f"{Fore.YELLOW}{prompt}{Style.RESET_ALL}").strip())
            if dato >= 0:
                return dato
            imprimir_error("El número debe ser positivo")
        except ValueError:
            imprimir_error("El campo no tiene que ser un numero valido")
            
def validar_input_int(prompt):
    """Valida que la entrada del usuario sea un número entero."""
    while True:
        try:
            dato = int(input(f"{Fore.YELLOW}{prompt}{Style.RESET_ALL}").strip())
            if dato >= 0:
                return dato
            imprimir_error("El número debe ser positivo")
        except ValueError:
            imprimir_error("El campo no tiene que ser un numero valido")



