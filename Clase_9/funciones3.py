# Ejercicio de tarea

# Usando Python como lenguaje, crea un programa que permita gestionar el
# inventario de una bodega.

# La bodega almacena artículos de los que se desea registrar para cada tipo
# de artículo el código numérico interno, el nombre del artículo, la cantidad de
# unidades en existencia (stock) y el nombre de la unidad o departamento de
# la empresa que lo dejó almacenado.

# Considera los siguientes requisitos:
# * Los datos de los artículos deben ser almacenados en una lista de listas o
# en una lista de diccionarios (sólo para valientes).
# * El programa debe permitir el ingreso y la eliminación de artículos.
# También debe permitir la búsqueda de un artículo mediante el código
# interno y la modificación del stock.
# * Las opciones deben presentarse mediante un menú.

inventario = []


def buscar_articulo(codigo: int):
    for art in inventario:
        if art["codigo"] == codigo:
            return art
    return None

def mostrar_articulo(articulo):
    print(
        f"Código: {articulo.get('codigo')}, "
        f"Nombre: {articulo.get('nombre')}, "
        f"Stock: {articulo.get('stock')}, "
        f"Departamento: {articulo.get('departamento')}"
    )

def ingresar_articulo():
    try:
        codigo = int(input("Código interno del artículo: "))
    except ValueError:
        print("Debe ingresar un número válido para el código.")
        return

    if buscar_articulo(codigo):
        print("Ya existe un artículo con ese código.")
        return

    nombre = input("Nombre del artículo: ").strip()
    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    partida = input("Departamento de la empresa: ").strip()
    if not partida:
        print("El departamento no puede estar vacío.")
        return

    try:
        stock = int(input("Cantidad en existencia: "))
        if stock < 0:
            raise ValueError
    except ValueError:
        print("El stock debe ser un número entero mayor o igual a cero.")
        return

    inventario.append(
        {
            "codigo": codigo,
            "nombre": nombre,
            "stock": stock,
            "departamento": partida,
        }
    )
    print("Artículo agregado con éxito.")


def eliminar_articulo():
    try:
        codigo = int(input("Código del artículo a eliminar: "))
    except ValueError:
        print("Código inválido.")
        return

    articulo = buscar_articulo(codigo)
    if not articulo:
        print("No se encontró el artículo.")
        return

    inventario.remove(articulo)
    print("Artículo eliminado.")

def buscar_por_codigo():
    try:
        codigo = int(input("Código del artículo a buscar: "))
    except ValueError:
        print("Código inválido.")
        return

    articulo = buscar_articulo(codigo)
    if articulo:
        mostrar_articulo(articulo)
    else:
        print("Artículo no encontrado.")

def modificar_stock():
    try:
        codigo = int(input("Código del artículo: "))
    except ValueError:
        print("Código inválido.")
        return

    articulo = buscar_articulo(codigo)
    if not articulo:
        print("Artículo no encontrado.")
        return

    try:
        nuevo_stock = int(input("Nuevo stock: "))
        if nuevo_stock < 0:
            raise ValueError
    except ValueError:
        print("El stock debe ser un entero mayor o igual a cero.")
        return

    articulo["stock"] = nuevo_stock
    print("Stock actualizado.")

def listar_inventario() -> None:
    if not inventario:
        print("El inventario está vacío.")
        return

    for articulo in inventario:
        mostrar_articulo(articulo)