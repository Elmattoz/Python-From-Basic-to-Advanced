#Ejercicio 5 — Reto de lógica: ahorro
#Una persona tiene un ahorro inicial y decide guardar una cantidad adicional.

#El programa debe solicitar:
#- Dinero inicial.
#- Cantidad que ahorra cada mes.
# Número de meses.
#Debe calcular:
#. Dinero ahorrado durante todos los meses.
#. Total acumulado.
#. Cuánto le falta para alcanzar una meta de $10.000.000.

dinicial = float(input("Ingrese el dinero inicial: "))
ahorro_mensual = float(input("Ingrese la cantidad que ahorra cada mes: "))
meses = int(input("Ingrese el número de meses: "))

dinero_ahorrado = ahorro_mensual * meses
total_acumulado = dinicial + dinero_ahorrado
if total_acumulado > 10000000:
    print("¡Felicidades! Has superado tu meta de $10.000.000.")
meta = 10000000
faltante = meta - total_acumulado
print("Dinero ahorrado durante todos los meses: $", dinero_ahorrado)
print("Total acumulado: $", total_acumulado)    
print("Faltante para alcanzar la meta de $10.000.000: $", faltante)