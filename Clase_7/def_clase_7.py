# Crear una función que permita calcular el área de un triángulo (a partir de la 
# base y la altura) y otra que permita calcular el área de un círculo (a partir 
# del radio). Las funciones deben crearse en un archivo de Python llamdo 
# 'funciones.py'. Crear un programa principal que presente al usuario las siguientes 
# opciones:
#   - 1 - Calcular tríangulo
#   - 2 - Calcular círculo
#   - 3 - Salir
# El programa principal debe permitir al usuario hacer los cálculos las veces 
# necesarias hasta que decida terminar (salir)


def area_triangulo(base, altura):
    area = (base * altura) / 2
    return area
# area_triangulo(5, 10)
# g1 = area_triangulo(5, 10)
# print(f"El área del triángulo es: {g1:.2f}")

def area_circulo(radio):
    pi = 3.1416
    area2 = pi * (radio ** 2)
    return area2
# area_circulo(7)
# g2 = area_circulo(7)
# print(f"El área del círculo es: {g2:.2f}")