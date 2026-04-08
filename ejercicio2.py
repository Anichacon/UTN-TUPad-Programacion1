#definir variables 

usuario_correcto= "alumno"
contraseña_correcta= "python123"
intentos=0
ingreso= False

while intentos<3:
    usuario=input("ingrese su usuario: ")
    contraseña=input("ingrese su contraseña: ")
    if usuario == usuario_correcto and contraseña == contraseña_correcta:
        print("has iniciado sesion")
        ingreso= True
        break
    else:
        intentos= intentos + 1
        print("error en usuario o contraseña, vuelve a intentarlo: ")

if intentos == 3:
    print("usuario bloqueado")


while ingreso == True:
    print("MENÚ")
    print("1. Ver estado de inscripción")
    print("2. Cambiar clave")
    print("3. Mostrar mensaje motivacional")
    print("4. Salir")

    opcion = input("Elija una opción del 1 al 4: ")

        
    if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 4:
            print("Opción inválida. Intente de nuevo.")
            continue
        
    opcion = int(opcion)
        
    if opcion == 1:
            print("Estado: Inscripto")
    elif opcion == 2:
            nueva_clave = input("Ingrese nueva clave: ")
            confirmacion = input("Confirme nueva clave: ")
            if nueva_clave == confirmacion:
                contraseña_correcta = nueva_clave
                print("Clave cambiada exitosamente.")
            else:
                print("Las claves no coinciden.")
    elif opcion == 3:
        print("vas por buen camino")
    elif opcion == 4:
        print("Salir")
        break