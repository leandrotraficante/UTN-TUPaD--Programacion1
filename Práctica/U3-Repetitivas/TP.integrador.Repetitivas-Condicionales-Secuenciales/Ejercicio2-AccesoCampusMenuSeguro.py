# Ejercicio 2 — “Acceso al Campus y Menú Seguro”
# Objetivo: Login con intentos + menú de acciones con validación estricta.

user = "alumno"
password = "python123"
intentos = 0
max_intentos = 3
estado_inscripcion = "INSCRIPTO"

login_exitoso = False

while intentos < max_intentos:
    user_ingresado = input("Ingrese usuario: ")
    password_ingresada = input("Ingrese password: ")

    if user_ingresado == user and password_ingresada == password:
        print("Login exitoso")
        login_exitoso = True
        break
    else:
        intentos += 1
        print(f"Credenciales inválidas. Intentos restantes: {max_intentos - intentos}")

if not login_exitoso:
    print("Cuenta bloqueada")
else:
    while True:
        print("** MENU **")
        print(
            "Seleccione opción: "
            "1: Ver estado de inscripción "
            "2: Cambiar clave "
            "3: Mostrar mensaje motivacional "
            "4: Salir "
        )
        seleccion_usuario = input("Opción: ")
        while not seleccion_usuario.isdigit() or not 1 <= int(seleccion_usuario) <= 4:
            print("Opción inválida. Ingrese un número del 1 al 4")
            seleccion_usuario = input("Opción: ")
        seleccion_usuario = int(seleccion_usuario)

        if seleccion_usuario == 1:
            print(f"Estado de inscripción: *{estado_inscripcion}*")

        elif seleccion_usuario == 2:
            print("*CAMBIAR CLAVE*")

            nueva_clave = input("Ingrese nueva clave (mínimo 6 caracteres): ")
            while len(nueva_clave) < 6:
                print("La clave debe tener mínimo 6 caracteres")
                nueva_clave = input("Ingrese nueva clave (mínimo 6 caracteres): ")

            confirmacion = input("Confirme la nueva clave: ")
            while confirmacion != nueva_clave:
                print("Las claves no coinciden, vuelva a intentarlo")
                confirmacion = input("Confirme la nueva clave: ")

            password = nueva_clave
            print("Clave actualizada correctamente")

        elif seleccion_usuario == 3:
            print("Seguí así!!")

        elif seleccion_usuario == 4:
            print("**SALIR**")
            break
