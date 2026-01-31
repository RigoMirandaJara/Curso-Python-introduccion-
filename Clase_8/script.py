import funciones as fn
notas2 = []
def mostrar_menu():
    while True:
        print("\nMenú de opciones")
        print("1 Agregar nota")
        print("2 Mostrar notas")
        print("3 Calcular promedio")
        print("4 Terminar")
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            fn.agregar_notas()
        elif opcion == '2':
            fn.mostrar_notas()
        elif opcion == '3':
            fn.calcular_promedio()
        elif opcion == '4':
            print("chau.")
            break
        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")

# __name__ == "__main__":
mostrar_menu()