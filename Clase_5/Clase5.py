
# Ejercicio 1

# Escriba un programa con Python que permita el ingreso de 3 notas de un estudiante
# y determine el promedio (media aritmética) final. Si el promedio es mayor o igual
# a 4,0 muestre el mensaje "Aprobado!", en caso contrario "Reprobado".

# Ejercicio 2

# Modifique el programa anterior de manera que se muestre el mensaje "Va a exámen"
# si el promedio se encuentra entre 4,0 y 5,0


""" Wendia colegas, nosepelien  
"""
import random 
calculo = 0

def promedio (*notas):
    for i in notas:
        if not isinstance(i, (int, float)):
            print("Todas las notas ingresadas deben ser números.")
            return
    calculo = sum(notas) / len(notas)
    if calculo <=7 and calculo >=5:
        print(f"Nota {calculo:.2f}\nAprobado\nEximido de examen.")
    elif calculo <5 and calculo >=4:
        print(f"Nota {calculo:.2f}\nDebe ir a examen")
    else:
        print(f"Nota {calculo:.2f}\nReprobado")      


alumno1 = [round(random.uniform(1,7), 1) for _ in range(10)]
# alumno2 = [1, 5.5, 6.6, 5.4, "siete"]   
promedio(*alumno1)

