import math

# 1) Crear un programa que imprima por pantalla el mensaje: “Hola Mundo!”

print("Hola Mundo!")


# 2) Crear un programa que pida al usuario su nombre e imprima por pantalla un saludo usando
# el nombre ingresado. Por ejemplo: si el usuario ingresa “Marcos”, el programa debe imprimir
# por pantalla “Hola Marcos!”. Consejo: esto será más sencillo si utilizas print(f…) para
# realizar la impresión por pantalla.

nombre = input("Ingrese su nombre: ")
print(f"Hola {nombre}!")


# 3) Crear un programa que pida al usuario su nombre, apellido, edad y lugar de residencia e
# imprima por pantalla una oración con los datos ingresados. Por ejemplo: si el usuario ingresa
# “Marcos”, “Pérez”, “30” y “Argentina”, el programa debe imprimir “Soy Marcos Pérez, tengo 30
# años y vivo en Argentina”. Consejo: esto será más sencillo si utilizas print(f…) para realizar
# la impresión por pantalla.

nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
edad = int(input("Ingrese su edad: "))
lugar = input("Ingrese su lugar de residencia: ")
print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {lugar}")


# 4) Crear un programa que pida al usuario el radio de un círculo e imprima por pantalla su área y
# su perímetro.

radio = float(input("Ingrese el radio del círculo: "))
area = round(math.pi * (radio**2), 2)
perimetro = round(2 * math.pi * radio, 2)
print(f"El área del círculo es {area} y el perímetro es {perimetro}")


# 5) Crear un programa que pida al usuario una cantidad de segundos e imprima por pantalla a
# cuántas horas equivale.

segundos = int(input("Ingrese la cantidad de segundos: "))
horas = round(segundos / 3600, 2)
print(f"{segundos} segundos es equivalente a {horas} horas")


# 6) Crear un programa que pida al usuario un número e imprima por pantalla la tabla de
# multiplicar de dicho número.

numero = int(input("Ingrese un número: "))
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")


# 7) Crear un programa que pida al usuario dos números enteros distintos del 0 y muestre por
# pantalla el resultado de sumarlos, dividirlos, multiplicarlos y restarlos.

numero1 = int(input("Ingrese el primer número (distinto de 0): "))
numero2 = int(input("Ingrese el segundo número (distinto de 0): "))
if numero1 == 0 or numero2 == 0:
    print("Los números no pueden ser 0")
else:
    print(f"La suma de {numero1} y {numero2} es {round(numero1 + numero2, 2)}")
    print(f"La resta de {numero1} y {numero2} es {round(numero1 - numero2, 2)}")
    print(
        f"La multiplicación de {numero1} y {numero2} es {round(numero1 * numero2, 2)}"
    )
    print(f"La división de {numero1} y {numero2} es {round(numero1 / numero2, 2)}")


# 8) Crear un programa que pida al usuario su altura y su peso e imprima por pantalla su índice
# de masa corporal. Tener en cuenta que el índice de masa corporal se calcula del siguiente
# modo:

altura = float(input("Ingrese su altura en metros: "))
peso = float(input("Ingrese su peso en kilogramos: "))
imc = round(peso / (altura**2), 2)
print(f"Su índice de masa corporal es {imc}")


# 9) Crear un programa que pida al usuario una temperatura en grados Celsius e imprima por
# pantalla su equivalente en grados Fahrenheit. Tener en cuenta la siguiente equivalencia:

temperatura = float(input("Ingrese la temperatura en grados Celsius: "))
fahrenheit = round((temperatura * 9 / 5) + 32, 2)
print(f"{temperatura} grados Celsius es equivalente a {fahrenheit} grados Fahrenheit")


# 10) Crear un programa que pida al usuario 3 números e imprima por pantalla el promedio de
# dichos números.

numero1 = int(input("Ingrese el primer número: "))
numero2 = int(input("Ingrese el segundo número: "))
numero3 = int(input("Ingrese el tercer número: "))
promedio = round((numero1 + numero2 + numero3) / 3, 2)
print(f"El promedio de {numero1}, {numero2} y {numero3} es {promedio}")
