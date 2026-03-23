# Ejercicio 4 — “Escape Room: La Bóveda”

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0
bloqueado = False

print("** ESCAPE ROOM: LA BÓVEDA **")

nombre_agente = input("Ingrese nombre del agente: ")
while not nombre_agente.isalpha():
    print("Nombre inválido, solo letras")
    nombre_agente = input("Ingrese nombre del agente: ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not bloqueado:

    print("** ESTADO **")
    print(f"Energía: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}")
    print(f"Alarma activa: {alarma}")

    print("Seleccione acción:")
    print("1: Forzar cerradura")
    print("2: Hackear panel")
    print("3: Descansar")

    opcion = input("Opción: ")

    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Opción inválida")
        opcion = input("Opción: ")

    opcion = int(opcion)


    if opcion == 1:

        energia = energia - 20
        tiempo = tiempo - 2

        forzar_seguidas = forzar_seguidas + 1

        if forzar_seguidas == 3:
            print("¡¡La cerradura se trabó!! Se activó la alarma.")
            alarma = True

        else:

            if energia < 40:
                print("Energía baja: riesgo de alarma")

                numero = input("Elige número 1-3: ")

                while not numero.isdigit() or int(numero) < 1 or int(numero) > 3:
                    print("Número inválido")
                    numero = input("Elige número 1-3: ")

                numero = int(numero)

                if numero == 3:
                    print("La alarma se activó!")
                    alarma = True

            if not alarma:
                cerraduras_abiertas = cerraduras_abiertas + 1
                print("Abriste una cerradura!")


    elif opcion == 2:

        energia = energia - 10
        tiempo = tiempo - 3
        forzar_seguidas = 0

        print("Hackeando panel...")

        for i in range(4):
            print("Progreso de hackeo...")
            codigo_parcial = codigo_parcial + "A"

        print(f"Código parcial: {codigo_parcial}")

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas = cerraduras_abiertas + 1
            print("El hackeo desbloqueó una cerradura!")


    elif opcion == 3:

        energia = energia + 15
        tiempo = tiempo - 1
        forzar_seguidas = 0

        if energia > 100:
            energia = 100

        if alarma:
            energia = energia - 10
            print("La alarma consume energía extra!")

        print("Descansaste y recuperaste energía")


    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("El sistema de seguridad bloqueó la bóveda!")
        bloqueado = True


if cerraduras_abiertas == 3:
    print(f"¡¡VICTORIA!! {nombre_agente} abrió la bóveda.")

elif bloqueado:
    print("DERROTA: el sistema se bloqueó por la alarma.")

else:
    print("DERROTA: te quedaste sin energía o sin tiempo.")