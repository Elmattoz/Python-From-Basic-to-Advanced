#Ejercicio 3 — Calculadora de salario
#Un trabajador recibe un salario mensual.

#El programa debe solicitar:
#- Salario mensual.
#- Días trabajados.
#Suponiendo que el mes tiene 30 días, calcula:
#1. Valor del salario diario.
#2. Salario correspondiente a los días trabajados.
#3. Cuánto dinero dejó de recibir respecto al mes completo.

salario_mesual = float(input("ingrese su salario mensual: "))
dias_trabajados = int(input("ingrese  los dias trabajados: "))
while True:
    dias_trabajados = int(input("ingrese  los dias trabajados: "))
    if (dias_trabajados < 1) or (dias_trabajados > 30):
        print("Error: El número de días trabajados no puede ser menor que 1 omayor a 30.")
        
    else:
        salario_diario = salario_mesual / 30
        salario_dias_trabajados = salario_diario * dias_trabajados
        dinero_perdido = salario_mesual - salario_dias_trabajados

        print("""
        Calculadora de salario
            """)
        print(f"salario mensual: {salario_mesual}")
        print(f"El valor del salario diario es: {salario_diario}")
        print(f"El salario correspondiente a los días trabajados es: {salario_dias_trabajados}")
        print(f"El dinero que dejó de recibir es: {dinero_perdido}")
        print("Gracias por usar la calculadora de salario. ¡Hasta luego!")
