# Ejercicio 1— “Caja del Kiosco”
# Objetivo: Simular una compra con validaciones y cálculo de total.

descuento = 0.10
total_sin_descuento = 0.00
total_con_descuento = 0.00

nombre_cliente = input("Ingrese su nombre: ")
while not nombre_cliente.isalpha():
    print("Nombre inválido, el nombre sólo puede contener letras")
    nombre_cliente = input("Ingrese su nombre: ")

productos_a_comprar = input("Ingrese cantidad de productos a comprar: ")
while not productos_a_comprar.isdigit() or int(productos_a_comprar) <= 0:
    print("Por favor ingrese un número entero positivo")
    productos_a_comprar = input("Ingrese cantidad de productos a comprar: ")
productos_a_comprar = int(productos_a_comprar)

for i in range(productos_a_comprar):

    precio_producto = input(f"Ingrese precio del producto {i+1}: ")
    while not precio_producto.isdigit() or int(precio_producto) <= 0:
        print("Por favor ingrese un precio válido")
        precio_producto = input(f"Ingrese precio del producto {i+1}: ")
    precio_producto = float(precio_producto)

    producto_descuento = input("El producto tiene descuento? (S/N): ").lower()
    while producto_descuento not in ["s", "n"]:
        print("Por favor ingrese una opción válida")
        producto_descuento = input("El producto tiene descuento? (S/N): ").lower()

    print(
        f"Producto {i+1} - Precio: {precio_producto:.2f} Descuento (S/N): {producto_descuento}"
    )

    total_sin_descuento += precio_producto
    if producto_descuento == "s":
        precio_final = precio_producto * (1 - descuento)
    else:
        precio_final = precio_producto
    total_con_descuento += precio_final

ahorro_total = total_sin_descuento - total_con_descuento
promedio_producto = total_con_descuento / productos_a_comprar


print("***Detalle de compra***")
print(f"Cliente: {nombre_cliente}")
print(f"Cantidad de productos: {productos_a_comprar}")
print(f"Total sin descuentos: ${total_sin_descuento:.2f}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro total: ${ahorro_total:.2f}")
print(f"Promedio por producto: ${promedio_producto:.2f}")
print("****GRACIAS VUELVA PRONTO****")
