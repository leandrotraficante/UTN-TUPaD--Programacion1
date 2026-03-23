# 1) Escribir un programa que solicite la edad del usuario. Si el usuario es mayor de 18 años,
# deberá mostrar un mensaje en pantalla que diga “Es mayor de edad”.

edad = int(input("Ingrese su edad: "))
if edad > 18:
    print("Es mayor de edad")
elif edad < 0:
    print("Ingrese una edad válida")
else:
    print("No es mayor de edad")


# 2) Escribir un programa que solicite su nota al usuario. Si la nota es mayor o igual a 6, deberá
# mostrar por pantalla un mensaje que diga “Aprobado”; en caso contrario deberá mostrar el
# mensaje “Desaprobado”.

nota = int(input("Ingrese su nota: "))
if nota <= 0:
    print("La nota ingrsada debe ser mayor a 0")
elif nota >= 6:
    print(f"Nota: {nota}, Aprobado :)")
else:
    print(f"Nota: {nota}, Desaprobado :(")


# 3) Escribir un programa que permita ingresar solo números pares. Si el usuario ingresa un
# número par, imprimir por en pantalla el mensaje "Ha ingresado un número par"; en caso
# contrario, imprimir por pantalla "Por favor, ingrese un número par". Nota: investigar el uso del
# operador de módulo (%) en Python para evaluar si un número es par o impar.

numero_par = int(input("Ingrese un número: "))
if numero_par % 2 == 0:
    print("Ha ingresado un número par")
else:
    print("Por favor, ingrese un número par")


# 4) Escribir un programa que solicite al usuario su edad e imprima por pantalla a cuál de las
# siguientes categorías pertenece:
# • Niño/a: menor de 12 años.
# • Adolescente: mayor o igual que 12 años y menor que 18 años.
# • Adulto/a joven: mayor o igual que 18 años y menor que 30 años.
# • Adulto/a: mayor o igual que 30 años.

edad_categoria = int(input("Ingrese su edad: "))

if edad_categoria < 0:
    print("Ingrese una edad válida")
elif edad_categoria < 12:
    print("Categoría: Niño/a")
elif edad_categoria < 18:
    print("Categoría: Adolescente")
elif edad_categoria < 30:
    print("Categoría: Adulto/a joven")
else:
    print("Categoría: Adulto/a")


# 5) Escribir un programa que permita introducir contraseñas de entre 8 y 14 caracteres
# (incluyendo 8 y 14). Si el usuario ingresa una contraseña de longitud adecuada, imprimir por en
# pantalla el mensaje "Ha ingresado una contraseña correcta"; en caso contrario, imprimir por
# pantalla "Por favor, ingrese una contraseña de entre 8 y 14 caracteres".
# Nota: investigue el uso de la función len() en Python para evaluar la cantidad de elementos
# que tiene un iterable tal como una lista o un string.

password = input("Ingrese contraseña: ")
if 8 <= len(password) <= 14:
    print("Ha ingresado una contraseña correcta")
else:
    print(
        "Contraseña invalida por favor ingrese una contraseña correcta de entre 8 y 14 caracteres"
    )


# 6) Escribir un programa que solicite al usuario el consumo mensual de energía eléctrica en
# kilovatios (kWh) e indique la categoría del consumo según el siguiente criterio:
# • Menor que 150 kWh: “Consumo bajo”.
# • Entre 150 y 300 kWh (inclusive): “Consumo medio”.
# • Mayor que 300 kWh: “Consumo alto”.
# Además, si el consumo supera los 500 kWh, mostrar un mensaje adicional que diga:
# “Considere medidas de ahorro energético”.
# El programa debe imprimir por pantalla la categoría correspondiente.

consumo_mensual_electricidad = float(
    input("Ingrese consumo mensual de energía eléctrica en kilovatios (kWh): ")
)
if consumo_mensual_electricidad < 0:
    print("Ingrese un número válido")
elif consumo_mensual_electricidad < 150:
    print("Consumo bajo")
elif consumo_mensual_electricidad <= 300:
    print("Consumo medio")
else:
    print("Consumo alto")
if consumo_mensual_electricidad > 500:
    print("Considere medidas de ahorro energético")


# 7) Escribir un programa que solicite una frase o palabra al usuario. Si el string ingresado
# termina con vocal, añadir un signo de exclamación al final e imprimir el string resultante por
# pantalla; en caso contrario, dejar el string tal cual lo ingresó el usuario e imprimirlo por
# pantalla.

vocales = "aeiou"
frase = input("Ingrese una palabra o frase corta: ")
if frase[-1].lower() in vocales:
    frase = frase + "!"
    print(frase)
else:
    print(frase)


# 8) Escribir un programa que solicite al usuario que ingrese su nombre y el número 1, 2 o 3
# dependiendo de la opción que desee:
# 1. Si quiere su nombre en mayúsculas. Por ejemplo: PEDRO.
# 2. Si quiere su nombre en minúsculas. Por ejemplo: pedro.
# 3. Si quiere su nombre con la primera letra mayúscula. Por ejemplo: Pedro.
# El programa debe transformar el nombre ingresado de acuerdo con la opción seleccionada por
# el usuario e imprimir el resultado por pantalla. Nota: investigue uso de las funciones upper(),
# lower() y title() de Python para convertir entre mayúsculas y minúsculas.

nombre_may_o_min = input("Ingrese su nombre: ")
opciones = int(
    input(
        "Ingrese: "
        "1. Si quiere su nombre en mayúsculas. Por ejemplo: PEDRO. "
        "2. Si quiere su nombre en minúsculas. Por ejemplo: pedro. "
        "3. Si quiere su nombre con la primera letra mayúscula. Por ejemplo: Pedro."
    )
)
if opciones == 1:
    print(nombre_may_o_min.upper())
elif opciones == 2:
    print(nombre_may_o_min.lower())
elif opciones == 3:
    print(nombre_may_o_min.title())
else:
    print("Ingrese opción válida")


# 9) Escribir un programa que pida al usuario la magnitud de un terremoto, clasifique la
# magnitud en una de las siguientes categorías según la escala de Richter e imprima el resultado
# por pantalla:
# • Menor que 3: "Muy leve" (imperceptible).
# • Mayor o igual que 3 y menor que 4: "Leve" (ligeramente perceptible).
# • Mayor o igual que 4 y menor que 5: "Moderado" (sentido por personas, pero
# generalmente no causa daños).
# • Mayor o igual que 5 y menor que 6: "Fuerte" (puede causar daños en estructuras
# débiles).
# • Mayor o igual que 6 y menor que 7: "Muy Fuerte" (puede causar daños significativos).
# • Mayor o igual que 7: "Extremo" (puede causar graves daños a gran escala).

magnitud_terremoto = float(input("Ingrese magnitud de terremoto: "))
if magnitud_terremoto < 0:
    print("Ingrese un número válido")
elif magnitud_terremoto < 3:
    print("Muy leve - imperceptible")
elif magnitud_terremoto < 4:
    print("Leve - ligeramente perceptible")
elif magnitud_terremoto < 5:
    print("Moderado - sentido por personas, pero generalmente no causa daños")
elif magnitud_terremoto < 6:
    print("Fuerte - puede causar daños en estructuras débiles")
elif magnitud_terremoto < 7:
    print("Muy fuerte - puede causar daños significativos")
else:
    print("Extremo - puede causar graves daños a gran escala")


# 10) Utilizando la información aportada en la siguiente tabla sobre las estaciones del año :

# Periodo del año           | Estación en el hemisferio norte           | Estación en el hemisferio sur
# 21/12 - 20/3 incluido     | Invierno                                  | Verano
# 21/3 - 20/6 incluido      | Primavera                                 | Otoño
# 21/6 - 20/9 incluido      | Verano                                    | Invierno
# 21/9 - 20/12 incluido     | Otoño                                     | Primavera

# Escribir un programa que pregunte al usuario en cuál hemisferio se encuentra (N/S), qué mes
# del año es y qué día es. El programa deberá utilizar esa información para imprimir por pantalla
# si el usuario se encuentra en otoño, invierno, primavera o verano.

hemisferio = input("En que hemisferio se encuentra? (Norte = N / Sur = S)").upper()
mes = int(input("Qué mes del año es (1 a 12)?"))
dia = int(input("Qué día es?"))

if mes < 1 or mes > 12 or dia < 1 or dia > 31:
    print("Ingrese fecha válida")
elif mes == 2 and dia > 29:
    print("Ingrese fecha válida")
elif mes in (4, 6, 9, 11) and dia > 30:
    print("Ingrese fecha válida")
else:
    if (mes == 12 and dia >= 21) or (mes == 1 or mes == 2) or (mes == 3 and dia <= 20):
        if hemisferio == "N":
            print("Usted se encuentra en Invierno")
        elif hemisferio == "S":
            print("Usted se encuentra en Verano")
        else:
            print("Ingrese hemisferio correcto (N o S)")

    elif (mes == 3 and dia >= 21) or (mes == 4 or mes == 5) or (mes == 6 and dia <= 20):
        if hemisferio == "N":
            print("Usted se encuentra en Primavera")
        elif hemisferio == "S":
            print("Usted se encuentra en Otoño")
        else:
            print("Ingrese hemisferio correcto (N o S)")

    elif (mes == 6 and dia >= 21) or (mes == 7 or mes == 8) or (mes == 9 and dia <= 20):
        if hemisferio == "N":
            print("Usted se encuentra en Verano")
        elif hemisferio == "S":
            print("Usted se encuentra en Invierno")
        else:
            print("Ingrese hemisferio correcto (N o S)")

    elif (mes == 9 and dia >= 21) or (mes == 10 or mes == 11) or (mes == 12 and dia <= 20):
        if hemisferio == "N":
            print("Usted se encuentra en Otoño")
        elif hemisferio == "S":
            print("Usted se encuentra en Primavera")
        else:
            print("Ingrese hemisferio correcto (N o S)")
