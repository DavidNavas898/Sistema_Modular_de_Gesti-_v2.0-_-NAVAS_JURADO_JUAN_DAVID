from persistencia import guardar_datos,limpiar_pantalla,enter
from tabulate import tabulate
CATEGORIAS = ("Laptops", "Smartphones", "Perifericos", "Accesorios", "Componentes")
def registrar_producto(inventario):
    print("="*55)
    print("REGISTRAR PRODUCTO".center(55))
    print("="*55)

    try:
        nombre= str(input("Ingrese el nombre del producto: ")).lower().strip()
        if nombre in inventario:
            print("Este producto ya existe en nuestro catalogo. ")
            print("Que desea actualizar? ")
            print("1.Precio")
            print("2.Stock")
            print("3.Cancelar")
            opcion_nombre = int(input("Ingrese la opcion a realizar con el producto: "))
            match opcion_nombre:
                case 1:
                    precio_nuevo = float(input("Ingrese el nuevo precio a añadir al producto: "))
                    inventario[nombre]["precio"] = precio_nuevo
                    print("Has cambiado el precio con exito! ")
                    guardar_datos(inventario)
                case 2:
                    stock_nuevo = int(input("Ingrese el nuevo stock del producto: "))
                    inventario[nombre]["stock"] = stock_nuevo
                    print("Has cambiado el stock con exito! ")
                    guardar_datos(inventario)
                case 3: 
                    pass
            enter()
            limpiar_pantalla()
            return
    except TypeError as d:
        print (f"Ingresaste un tipo de dato incorrecto {d}")
        return
    except Exception as d:
        print(f"Ocurrio un error inesperado {d}")
        return
    try:
        precio = float(input("Ingrese un precio para el producto: "))
        if precio <= 0:
            print ("El precio debe ser mayor a 0 ")
            return
    except ValueError as a:
        print(f"Ingresaste un tipo de valor incorrecto {a}")
        return
    except Exception as a:
        print(f"Ocurrio un error inesperado {a}")
        return

    try:
        stock = int(input("Ingrese el stock a añadir para el producto: "))
        if stock <= 0:
            print ("El stock debe ser mayor a 0 ")
            return
    except ValueError as b:
        print(f"Ingresaste un tipo de valor incorrecto {b}")
        return
    except Exception as b:
        print(f"Ocurrio un error inesperado {b}")
        return

    try:
        for indice,cat in enumerate(CATEGORIAS,1):
            print (f"{indice}. {cat}")

        opcion_cat=int(input("Ingrese la categoria en la cual quiere ingresar el producto: "))
        if 0 < opcion_cat <= len(CATEGORIAS):
            cate = CATEGORIAS[opcion_cat-1]
        else:
            print("Has ingresado un digito de una categoria inexistente")
            return
    except ValueError as c:
        print(f"Error {c}")
        return
    except Exception as c:
        print(f"Ocurrio un error inesperado {c}")
        return

    inventario[nombre]={
        "precio":precio,
        "stock":stock,
        "categoria": cate
    }

    guardar_datos(inventario)

    print ("Has registrado el producto con exito!!")
    enter()
    limpiar_pantalla()
def visualizar_producto(inventario):
    productos_ordenados = list(inventario.items())

    for i in range(len(productos_ordenados)):
        for j in range (len(productos_ordenados)-i-1):
            if productos_ordenados[j][1]["precio"] > productos_ordenados[j+1][1]["precio"]:
                productos_ordenados[j],productos_ordenados[j+1] = productos_ordenados[j+1],productos_ordenados[j]    
    
    tabla = []

    for nombre,datos in productos_ordenados:
        tabla.append([nombre, f"{datos['precio']:,.0f}", datos["stock"], datos["categoria"]])
    print("="*55)
    print("PRODUCTOS".center(55))
    print("="*55)
    print(tabulate(tabla,headers=["Producto","Precio","Stock","Categoria"],tablefmt="grid"))
    enter()
    limpiar_pantalla() 
def reporte_categorias(inventario):
    filtrado = set()
    for i in inventario.values():
        filtrado.add(i["categoria"])
    
    print ("="*55)
    print("REPORTE DE CATEGORIAS")
    print("="*55)
    for i,j in enumerate(filtrado,1):
        print(f"{i}. {j}")
    enter()
    limpiar_pantalla()




    
