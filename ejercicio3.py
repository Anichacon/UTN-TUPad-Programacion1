#hay dos dias de atencion: lunes (4 turnos) y martes (3 turnos)
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""


operador = input("Ingrese nombre del operador: ")
while not operador.isalpha():
    operador = input("Error. Ingrese solo letras: ")

# Menu repetitivo
opcion = ""

while opcion != "5":
    print("--- MENU ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input("Seleccione opción: ")

    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
        opcion = input("No es una opcion, intentelo de nuevo: ")

  #Reservar dia  

    if opcion == "1":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        while dia != "1" and dia != "2":
            dia = input("Error. Elegir 1 o 2: ")

        nombre = input("Nombre del paciente: ")
        while not nombre.isalpha():
            nombre = input("solo puede ingresar letras: ")

        if dia == "1":
            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("ya tienes turno ese dia.")
            else:
                if lunes1 == "":
                    lunes1 = nombre
                elif lunes2 == "":
                    lunes2 = nombre
                elif lunes3 == "":
                    lunes3 = nombre
                elif lunes4 == "":
                    lunes4 = nombre
                else:
                    print("No hay disponibilidad el Lunes.")
                    continue
                print("Turno reservado.")

        else:  
            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("ya tienes turno el martes.")
            else:
                if martes1 == "":
                    martes1 = nombre
                elif martes2 == "":
                    martes2 = nombre
                elif martes3 == "":
                    martes3 = nombre
                else:
                    print("No hay disponibilidad el Martes.")
                    continue
                print("Turno reservado.")

    # cancelacion de turno
    elif opcion == "2":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        while dia != "1" and dia != "2":
            dia = input("Tiene que elegir opcion 1 o 2: ")

        nombre = input("Nombre del paciente: ")
        while not nombre.isalpha():
            nombre = input("Error. Solo letras: ")

        encontrado = False

        if dia == "1":
            if lunes1 == nombre:
                lunes1 = ""
                encontrado = True
            elif lunes2 == nombre:
                lunes2 = ""
                encontrado = True
            elif lunes3 == nombre:
                lunes3 = ""
                encontrado = True
            elif lunes4 == nombre:
                lunes4 = ""
                encontrado = True

        else:
            if martes1 == nombre:
                martes1 = ""
                encontrado = True
            elif martes2 == nombre:
                martes2 = ""
                encontrado = True
            elif martes3 == nombre:
                martes3 = ""
                encontrado = True

        if encontrado:
            print("Turno cancelado.")
        else:
            print("Paciente no encontrado.")

    # agenda del dia
    elif opcion == "3":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        while dia != "1" and dia != "2":
            dia = input("Error. Elegir 1 o 2: ")

        if dia == "1":
            print("\nAgenda Lunes:")
            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
            print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")
        else:
            print("\nAgenda Martes:")
            print("Turno 1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")

   # Resumen

    elif opcion == "4":
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1

        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1

        disponibles_lunes = 4 - ocupados_lunes
        disponibles_martes = 3 - ocupados_martes

        print("\n--- RESUMEN ---")
        print("Lunes -> Ocupados:", ocupados_lunes, "| Libres:", disponibles_lunes)
        print("Martes -> Ocupados:", ocupados_martes, "| Libres:", disponibles_martes)

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate en cantidad de turnos")

print("Saliendo.")