# Ejercicio de tarea:

# Determinar el promedio de las N notas de un estudiante. Las notas deben almacenarse
# en una lista y el programa debe soportar las operaciones: agregar nota, quitar notas,
# mostrar notas y mostrar promedio

# Menú de operaciones
# 1 - Agregar nota
# 2 - Quitar nota
# 3 - Mostrar notas
# 4 - Mostrar promedio
# 5 - Terminar

notas = []

def agregar_notas():
    input_str = input("Ingrese las notas separadas por comas: ")
    notas_input = input_str.split(',')
    
    for nota in notas_input:
        try:
            nota_float = float(nota.strip())
            if 1 <= nota_float <= 7:
                notas.append(nota_float) # aqui ocurre toda la magia 
                print(f"Nota {nota_float:g} agregada.")
            else:
                print(f"Entrada no válida: {nota}.Debe estar entre 1 y 7.")
        except ValueError:
            print(f"Entrada no válida: '{nota}'")

def mostrar_notas():
    if len(notas) == 0:
        print("No hay notas para mostrar.")
    else:
        #print(f"Notas:{notas}")
        for i, nota in enumerate(notas):
            print(f"{i + 1}: {nota:g}")

def calcular_promedio():
    if len(notas) == 0:
        print("No hay notas para calcular el promedio.")
    else:
        promedio = round(sum(notas) / len(notas), 2)
        print(f"El promedio de las notas es: {promedio:g}")

def eliminar_nota():
    if len(notas) == 0:
        print("No hay notas para eliminar.")
    else:
        mostrar_notas()
        try:
            indice = int(input("Ingrese el número de la nota a eliminar: ")) - 1
            if 0 <= indice < len(notas):
                nota_eliminada = notas.pop(indice)
                print(f"Nota {nota_eliminada:g} eliminada.")
            else:
                print("Índice fuera de rango.")
        except ValueError:
            print("Entrada no válida. Por favor ingrese un número.")

