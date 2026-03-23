# Ejercicio 5 — “Escape Room:"La Arena del Gladiador"

gladiador_vit = 100
enemigo_vit = 100
pociones_vit_q = 3
pociones_vit_curacion = 30
gladiador_ataque_base = 15
gladiador_ataque_critico = 1.5
enemigo_ataque_base = 12
nombre_enemigo = "Hércules"
ataque_rafaga = 5

print("** BIENVENIDO A LA ARENA **")
nombre_gladiador = input("Ingrese su nombre: ")
while not nombre_gladiador.isalpha():
    print("Nombre invalido, el nombre solo puede contener letras")
    nombre_gladiador = input("Ingrese su nombre: ")

print("** INICIO DEL COMBATE **")
print(
    f"{nombre_gladiador} (HP: {gladiador_vit}) vs {nombre_enemigo} (HP: {enemigo_vit}) || Pociones disponibles: {pociones_vit_q}"
)

while gladiador_vit > 0 and enemigo_vit > 0:
    print("Seleccione acción: " "1: Ataque pesado " "2: Ataque ráfaga " "3: Curarse")

    seleccion_jugador = input("Opción: ")
    while (not seleccion_jugador.isdigit()) or (
        int(seleccion_jugador) < 1 or int(seleccion_jugador) > 3
    ):
        print("Selección inválida, por favor elija una opción válida")
        seleccion_jugador = input("Opción: ")

    seleccion_jugador = int(seleccion_jugador)

    if seleccion_jugador == 1:
        print(f"{nombre_gladiador} realiza *ATAQUE PESADO*")
        if enemigo_vit < 20:
            print("**GOLPE CRÍTICO**")
            ataque_total = gladiador_ataque_base * gladiador_ataque_critico
            print(f"golpeaste al enemigo por {ataque_total}")
            enemigo_vit = enemigo_vit - ataque_total
        else:
            print("*ATAQUE PESADO*")
            print(f"golpeaste al enemigo por {gladiador_ataque_base}")
            enemigo_vit = enemigo_vit - gladiador_ataque_base
        if enemigo_vit < 0:
            enemigo_vit = 0

    elif seleccion_jugador == 2:
        print(f"{nombre_gladiador} realiza *ATAQUE RÁFAGA*")
        for i in range(3):
            enemigo_vit = enemigo_vit - ataque_rafaga
            print(f"¡¡ATACASTE AL ENEMIGO POR {ataque_rafaga} PUNTOS DE DAÑO!!")
            if enemigo_vit <= 0:
                enemigo_vit = 0
                break

    elif seleccion_jugador == 3:
        print(f"{nombre_gladiador} utiliza Poción de Curación")
        if pociones_vit_q <= 0:
            print("¡No tienes pociones disponibles! Pierdes el turno")

        elif gladiador_vit == 100:
            print("Tu vida ya está al máximo, pierdes el turno!!")

        else:
            gladiador_vit = gladiador_vit + pociones_vit_curacion

            if gladiador_vit > 100:
                gladiador_vit = 100

            pociones_vit_q = pociones_vit_q - 1
            print(f"Te curaste! Tu vida actual es de {gladiador_vit} HP")

    if enemigo_vit > 0:
        print(
            f"** EL ENEMIGO TE ATACÓ, HAS PERDIDO {enemigo_ataque_base} PUNTOS DE VIDA"
        )
        gladiador_vit = gladiador_vit - enemigo_ataque_base

        if gladiador_vit < 0:
            gladiador_vit = 0

    print(
        f"{nombre_gladiador} (HP: {gladiador_vit}) vs {nombre_enemigo} (HP: {enemigo_vit}) || Pociones disponibles: {pociones_vit_q}"
    )

if enemigo_vit == 0:
    print(f"¡¡VICTORIA!! {nombre_gladiador} es el vencedor!!")
else:
    print("**DERROTA** Te han vencido!")
