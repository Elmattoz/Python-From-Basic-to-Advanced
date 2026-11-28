contraseña = "contraseña123"
intentos = 0

while intentos < 3:
    ingreso = input("ingrese la contraseña: ")
    if ingreso == contraseña:
        print("acceso permitido")
        break
    else:
        print("contraseña incorrecta, intente de nuevo")
        intentos += 1
else:
    print("demasiados intentos fallidos, acceso denegado")