# Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

operador = input("Ingrese nombre del operador: ")
while not operador.isalpha():
    print("Nombre inválido")
    operador = input("Ingrese nombre del operador: ")

while True:

    print("** MENU AGENDA **")
    print("1: Reservar turno")
    print("2: Cancelar turno")
    print("3: Ver agenda del día")
    print("4: Ver resumen general")
    print("5: Cerrar sistema")

    opcion = input("Seleccione opción: ")

    while not opcion.isdigit() or not 1 <= int(opcion) <= 5:
        print("Opción inválida")
        opcion = input("Seleccione opción: ")

    opcion = int(opcion)

    if opcion == 1:

        dia = input("Seleccione día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or not 1 <= int(dia) <= 2:
            print("Día inválido")
            dia = input("Seleccione día (1=Lunes, 2=Martes): ")

        dia = int(dia)

        nombre = input("Ingrese nombre del paciente: ")
        while not nombre.isalpha():
            print("Nombre inválido")
            nombre = input("Ingrese nombre del paciente: ")

        if dia == 1:

            if (
                nombre == lunes1
                or nombre == lunes2
                or nombre == lunes3
                or nombre == lunes4
            ):
                print("Ese paciente ya tiene turno el lunes")

            elif lunes1 == "":
                lunes1 = nombre
                print("Turno reservado en Lunes - Turno 1")

            elif lunes2 == "":
                lunes2 = nombre
                print("Turno reservado en Lunes - Turno 2")

            elif lunes3 == "":
                lunes3 = nombre
                print("Turno reservado en Lunes - Turno 3")

            elif lunes4 == "":
                lunes4 = nombre
                print("Turno reservado en Lunes - Turno 4")

            else:
                print("No hay turnos disponibles el lunes")

        elif dia == 2:

            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Ese paciente ya tiene turno el martes")

            elif martes1 == "":
                martes1 = nombre
                print("Turno reservado en Martes - Turno 1")

            elif martes2 == "":
                martes2 = nombre
                print("Turno reservado en Martes - Turno 2")

            elif martes3 == "":
                martes3 = nombre
                print("Turno reservado en Martes - Turno 3")

            else:
                print("No hay turnos disponibles el martes")

    elif opcion == 2:

        dia = input("Seleccione día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or not 1 <= int(dia) <= 2:
            print("Día inválido")
            dia = input("Seleccione día (1=Lunes, 2=Martes): ")

        dia = int(dia)

        nombre = input("Ingrese nombre del paciente a cancelar: ")
        while not nombre.isalpha():
            print("Nombre inválido")
            nombre = input("Ingrese nombre del paciente: ")

        if dia == 1:

            if lunes1 == nombre:
                lunes1 = ""
                print("Turno cancelado")

            elif lunes2 == nombre:
                lunes2 = ""
                print("Turno cancelado")

            elif lunes3 == nombre:
                lunes3 = ""
                print("Turno cancelado")

            elif lunes4 == nombre:
                lunes4 = ""
                print("Turno cancelado")

            else:
                print("Paciente no encontrado")

        elif dia == 2:

            if martes1 == nombre:
                martes1 = ""
                print("Turno cancelado")

            elif martes2 == nombre:
                martes2 = ""
                print("Turno cancelado")

            elif martes3 == nombre:
                martes3 = ""
                print("Turno cancelado")

            else:
                print("Paciente no encontrado")

    elif opcion == 3:

        dia = input("Seleccione día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or not 1 <= int(dia) <= 2:
            print("Día inválido")
            dia = input("Seleccione día (1=Lunes, 2=Martes): ")

        dia = int(dia)

        if dia == 1:

            print("Agenda Lunes")

            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
            print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")

        elif dia == 2:

            print("Agenda Martes")

            print("Turno 1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")

    elif opcion == 4:

        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes += 1
        if lunes4 != "":
            ocupados_lunes += 1

        if martes1 != "":
            ocupados_martes += 1
        if martes2 != "":
            ocupados_martes += 1
        if martes3 != "":
            ocupados_martes += 1

        libres_lunes = 4 - ocupados_lunes
        libres_martes = 3 - ocupados_martes

        print("Resumen General")
        print(f"Lunes: {ocupados_lunes} ocupados / {libres_lunes} libres")
        print(f"Martes: {ocupados_martes} ocupados / {libres_martes} libres")

        if ocupados_lunes > ocupados_martes:
            print("El día con más turnos es: Lunes")

        elif ocupados_martes > ocupados_lunes:
            print("El día con más turnos es: Martes")

        else:
            print("Hay empate de turnos entre ambos días")

    elif opcion == 5:
        print("Sistema cerrado")
        break
