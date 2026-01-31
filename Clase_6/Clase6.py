# Ejercicio de tarea:
# Una empresa necesita determinar el sueldo liquido que se debe pagar a sus empleados.
# El sueldo líquido se determina a partir del sueldo bruto menos el 21,5% de descuento
# en impuestos. Agregar un bono en base a los siguientes rangos de sueldo:
#  -  inferior a 600 mil el bono es de 20 mil
#  -  entre 600 y 900 mil el bono es de 25 mil
#  -  superior a 900 mil el bono es de 30 mil
# Mostrar el sueldo líquido para una cantidad inicialmente desconocida de empleados.

""" wendia colegas nosepelien """
import random 
def calcular_sueldo_liquido(sueldo_bruto):  
    if sueldo_bruto > 900000:       
        bono = 30000 
    elif sueldo_bruto > 600000:
        bono = 25000
    else: 
        bono = 20000 
    Sueldo2 = sueldo_bruto + bono 
    descuento = Sueldo2 * 0.215 
    sueldo_liquido = Sueldo2 - descuento 
    return sueldo_liquido, bono, descuento

cantidad_de_empleados = int(input("Ingrese la cantidad de tabajadores: "))
for i in range(cantidad_de_empleados):
    sueldo_aleatorio = random.randint(600000, 1300000) 
    sueldo_liquido, bono, descuento = calcular_sueldo_liquido(sueldo_aleatorio)
    print("-----------------------------------")
    print(f"Trabajador número {i+1}\nSueldo bruto de -> $ {sueldo_aleatorio:,.0f} pesos\nbono de -> $ {bono:,.0f} pesos\nDescuento de -> ${descuento:,.0f} pesos\nSu sueldo líquido es -> ${sueldo_liquido:,.0f} pesos\n".replace(',', '.'))


