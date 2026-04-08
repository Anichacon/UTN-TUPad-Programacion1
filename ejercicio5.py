

#Nombre con validación
nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha() or len(nombre) == 0:
    print("nombre incorrecto (solo letras).")
    nombre = input("Nombre del Gladiador: ")

#variable iniciales sin preguntar al usuario
vida_del_gladiador = 100          
vida_enemigo = 100          
pociones = 3                
danio_pesado = 15           
danio_enemigo = 12         
turno_jugador = True        

print("\n ciclo de combate")

while vida_del_gladiador > 0 and vida_enemigo > 0:

    print(f"\n{nombre} (HP: {vida_del_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    print("¿que quieres hacer?")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")

    opcion = input("Opción: ")

#validacion del menu
    while not opcion.isdigit() or int(opcion) not in [1, 2, 3]:
        print("incorrecto! ingrese un número válido.")
        opcion = input("ingrese otra opcion: ")

    opcion = int(opcion)

    #Ataque Pesado
    if opcion == 1:
        danio = danio_pesado

        if vida_enemigo < 20:
            danio = danio_pesado * 1.5 
            print("¡Golpe Crítico!")

        vida_enemigo -= danio
        print(f"¡Atacaste al enemigo por {danio} puntos de daño!")

    #Ráfaga Veloz
    elif opcion == 2:
        for i in range(3):
            vida_enemigo -= 5
            print("Golpe conectado por 5 de daño")

    #Curar
    elif opcion == 3:
        if pociones > 0:
            vida_del_gladiador += 30
            pociones -= 1
            print("te has curado")
        else:
            print("¡No quedan pociones! perdiste el turno")

    #turno enemigo
    if vida_enemigo > 0:
        vida_del_gladiador -= danio_enemigo
        print(f"el enemigo te ataco por {danio_enemigo} puntos de daño")

#Resultados
print("\n Juego Terminado ----resultados finales---")
if vida_del_gladiador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")