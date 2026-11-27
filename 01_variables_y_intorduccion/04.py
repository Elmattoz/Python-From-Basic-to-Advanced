#Ejercicio 4 — Compra en una tienda
#Una persona compra varios productos.

#El programa debe pedir:
#- Nombre del producto.
#- Precio unitario.
#- Cantidad comprada.
#Calcular:
#- Subtotal.
#- IVA del 19%.
#- Total de la compra.

nombre_producto = input("Ingrese el nombre del producto: ")
precio_unitario = float(input("ingrese el precio unitario del producto: "))
cantidad_comprada = int(input("Ingrese la cantidad comprada: "))

subtotal = precio_unitario * cantidad_comprada
iva = subtotal * 0.19
total_compra = subtotal + iva

print("""Calculadora de compra en tienda
""")
print(f"Nombre del producto: {nombre_producto}")
print(f"Precio unitario: {precio_unitario}")        
print(f"Cantidad comprada: {cantidad_comprada}")
print(f"Subtotal: {subtotal}")
print(f"IVA (19%): {iva}")
print(f"Total de la compra: {total_compra}")
