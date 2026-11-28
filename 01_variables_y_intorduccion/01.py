#informacion personal ejercicio 1
#Crea un programa que solicite:
#- Nombre.
#- Edad.
#- Ciudad.
#- Carrera que estudia.

año = int(input("ingrese el año actual: "))
nombre = input("ingrese su nombre: ")
edad = int(input("ingrese su edad: "))
ciudad = input("ingrese su ciudad: ")
carrera_que_estudia = input("ingrese su carrera de estudio universitaria: ")
año_nacimiento = año - edad

print("informacion personal del usuario")

print(f"el nombre del usuario es:{nombre}")
print(f"la edad del usuario es:{edad}")
print(f"el año de nacimiento del usuario es:{año_nacimiento}")
print(f"la ciudad de recidencia es:{ciudad}")
print(f"la carrera que estudia es:{carrera_que_estudia}")


