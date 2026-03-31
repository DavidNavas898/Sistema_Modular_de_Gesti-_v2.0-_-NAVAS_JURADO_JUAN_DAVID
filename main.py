from procesamiento import registrar_producto,visualizar_producto,reporte_categorias
from persistencia import cargar_datos,limpiar_pantalla,enter,guardar_datos
def main():
    inventario = cargar_datos()
    while True:
        try:
            print("="*55)
            print("SISTEMA MODULAR DE GESTION")
            print("="*55)
            print("1.Registrar productos")
            print("2.Visualizar productos")
            print("3.Reporte de categorias")
            print("4.Salir")
            print("")
            
            opcion = int(input("Ingrese la opcion a realizar: "))
            enter()
            limpiar_pantalla()

            match opcion:
                case 1:
                    inventario = cargar_datos()
                    registrar_producto(inventario)
                case 2:
                    inventario = cargar_datos()
                    visualizar_producto(inventario)
                case 3:
                    inventario = cargar_datos()
                    reporte_categorias(inventario)
                case 4:
                    print("Saliendo....")
                    guardar_datos(inventario)
                    break
        except TypeError as a:
            print(f"El tipo de dato ingresado es incorrecto {a}")
        except Exception as a:
            print(f"Ocurrio un error inesperado {a}")


main()
