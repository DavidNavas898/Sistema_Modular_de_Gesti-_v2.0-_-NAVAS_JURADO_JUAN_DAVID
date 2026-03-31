import json
import os

ARCHIVO = "inventario.json"

#FUNCIONES JSON
def cargar_datos():
    if os.path.exists(ARCHIVO):
        try:
            with open(ARCHIVO, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            print("El archivo JSON esta corrupto, iniciando con inventario vacio")
            return {}
        except PermissionError:
            print("No tienes permisos para leer el archivo")
            return {}
        except Exception as e:
            print(f"Error inesperado al leer el archivo: {e}")
            return {}
    else:
        return {}
    
def guardar_datos(inventario):
    try:
        with open(ARCHIVO, "w") as file:
            json.dump(inventario, file, indent=4)
    except PermissionError:
        print("No tienes permisos para guardar el archivo")
    except Exception as e:
        print(f"Error inesperado al guardar: {e}")

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def enter():
    input("\nPresiona Enter para continuar...")