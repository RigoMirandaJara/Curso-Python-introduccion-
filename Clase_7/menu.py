import def_clase_7 as vane
def main():
    while True:
        print("Seleccione una opción:")
        print("1 - Calcular triángulo")
        print("2 - Calcular círculo")
        print("3 - Salir")
        
        opcion = input("Ingrese su opción (1/2/3): ")
        
        if opcion == '1':
            base = float(input("Ingrese la base del triángulo: "))
            altura = float(input("Ingrese la altura del triángulo: "))
            area = vane.area_triangulo(base, altura)
            print(f"El área del triángulo es: {area:.2f}")
        
        elif opcion == '2':
            radio = float(input("Ingrese el radio del círculo: "))
            area = vane.area_circulo(radio)
            print(f"El área del círculo es: {area:.2f}")
        
        elif opcion == '3':
            print("Saliendo del programa.")
            break
        
        else:
            print("Opción no válida. Por favor, intente de nuevo.")
main()