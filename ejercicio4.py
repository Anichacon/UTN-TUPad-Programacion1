# Variables iniciales (no se piden por teclado)
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

forzarcerradura = 0

# pedir nombre del agente y validar con isalpha
nombre = input("Ingresá el nombre del agente: ")
while not nombre.isalpha():
    nombre = input("Error! solo letras: ")

print(f"\nBienvenido, agente {nombre}.\n")

#proceso (menu de acciones)
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("\n BLOQUEADO POR ALARMA ")
        break

    print("\n--- ESTADO ---")
    print(f"Energía: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}")
    print(f"Alarma: {alarma}")
    print(f"Código parcial: {codigo_parcial}")

    print("\n1. Forzar cerradura (-20 energía, -2 tiempo)")
    print("2. Hackear panel (-10 energía, -3 tiempo)")
    print("3. Descansar (+15 energía, -1 tiempo)")

    opcion = input("Elegí una opción: ")
    while not opcion.isdigit() or int(opcion) not in [1, 2, 3]:
        opcion = input("Tienes que elegir un opcion (1,2,3): ")

    opcion = int(opcion)

    #forzar cerradura
    if opcion == 1:
        energia -= 20
        tiempo -= 2
        forzarcerradura += 1

        if forzarcerradura == 3:
            print("\La cerradura se trabo")
            alarma = True
            forzarcerradura = 0
            continue

        if energia < 40:
            numero = input("Riesgo de alarma. Elegí un número (1-3): ")
            while not numero.isdigit() or int(numero) not in [1, 2, 3]:
                numero = input("Error. Elegí 1, 2 o 3: ")

            if int(numero) == 3:
                alarma = True
                print("Alarma activada!")

        if not alarma:
            cerraduras_abiertas += 1
            print("Cerradura abierta!")

   #hackear panel 
    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        forzarcerradura = 0

        print("\nHackear panel")
        for i in range(4):
            codigo_parcial += "A"
            print(f"Progreso: {codigo_parcial}")

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("se ha abierto una cerradura.")

    #Descansar
    elif opcion == 3:
        energia += 15
        if energia > 100:
            energia = 100

        tiempo -= 1
        forzarcerradura = 0

        if alarma:
            energia -= 10
            print("-10 energia extra")


# Condiciones de fin
print("\n--- RESULTADO ---")
if cerraduras_abiertas == 3:
    print("Has ganado")
elif energia <= 0 or tiempo <= 0:
    print("Has perdido intentalo de nuevo.")
elif alarma:
    print("has perdido, bloqueo por alarma.")