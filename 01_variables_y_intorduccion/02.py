#Ejercicio 2 — Calculadora de operaciones básicas
#Solicita dos números al usuario y calcula:
#- Suma.
#- Resta.
#- Multiplicación.
#- División.

numero1 = float(input("Ingrese el primer número: "))
numero2 = float(input("Ingrese el segundo número: "))
operacion = input("Ingrese la operación que desea realizar (+, -, *, /, **): ")

if operacion == "+":
    resultado = numero1 + numero2
    print(f"El resultado de la suma es: {resultado}")
elif operacion == "-":
    resultado = numero1 - numero2
    print(f"El resultado de la resta es: {resultado}")
elif operacion == "*":
    resultado = numero1 * numero2
    print(f"El resultado de la multiplicación es: {resultado}")
elif operacion == "/":
    if numero2 != 0:
        resultado = numero1 / numero2
        print(f"El resultado de la división es: {resultado}")
    else:
        print("Error: No se puede dividir entre cero.")
elif operacion == "**":
    resultado = numero1 ** numero2
    print(f"El resultado de la potencia es: {resultado}")
else:
    print("Operación no válida. Por favor, ingrese una operación válida (+, -, *, /).")