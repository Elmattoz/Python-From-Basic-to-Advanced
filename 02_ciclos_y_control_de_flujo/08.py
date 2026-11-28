salario_mensual = float(input("ingrese su salario mensual: "))

while True:
    ingrese_dias_trabajados = int(input("ingrse los dias trabajados: "))
    if ingrese_dias_trabajados < 1 or ingrese_dias_trabajados > 30:
        print("ingrese un numero valido de dias trabajados")
        
    else:
        break

salario_diario = salario_mensual / 30
salario_total = salario_diario * ingrese_dias_trabajados
dinero_perdido = salario_mensual - salario_total
print("su salario total es: ", salario_total)
print("el dinero perdido es: ", dinero_perdido)
print("salario mensual: ", salario_mensual)
print("salario diario: ", salario_diario)
