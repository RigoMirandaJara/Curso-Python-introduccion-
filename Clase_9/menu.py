
from funciones3 import ingresar_articulo
from funciones3 import eliminar_articulo
from funciones3 import buscar_por_codigo
from funciones3 import modificar_stock
from funciones3 import listar_inventario
    
def menu() -> None:
    opciones = {
        "1": ("Ingresar artículo", ingresar_articulo),
        "2": ("Eliminar artículo", eliminar_articulo),
        "3": ("Buscar por código", buscar_por_codigo),
        "4": ("Modificar stock", modificar_stock),
        "5": ("Listar inventario", listar_inventario),
        "6": ("Salir", None),
    }

    while True:
        print("\n--- Menú de inventario ---")
        for llave, (texto, _) in opciones.items():
            print(f"{llave}. {texto}")

        eleccion = input("Seleccione una opción: ").strip()
        if eleccion not in opciones:
            print("Opción inválida.")
            continue

        if eleccion == "6":
            print("Saliendo...")
            break

        _, accion = opciones[eleccion]
        if accion:
            accion()


menu()