#pedir nombre, validar para que contenga solo letras y que no este vacio

nombre = ""
while not nombre.isalpha():
    nombre= input("ingrese un nombre: ")
    if not nombre.isalpha():
        print("el nombre debe contener solo letras y no debe estar vacio")

#pedir cantidad de productos y validar
cant_productos = ""

while not cant_productos.isdigit() or int(cant_productos) <= 0:
    cant_productos = input ("ingrese la cantidad de productos: ")
    if not cant_productos.isdigit() or int(cant_productos) <= 0:
        print("error debe ingresar un numero entero positivo")

cant_productos= int(cant_productos)
total_con_descuento= 0
total_sin_descuento=0

#proceso pedido de precio por producto

for i in range(1,cant_productos+1):
    precio= input(f"producto {i} - precio: ")

precio = int(precio)
total_sin_descuento += precio

#si tiene descuento

descuento= input(" ¿el producto tiene descuento si (s) o no (n): ").lower()
while descuento!= "n" and descuento!= "s":
    print("debe colocar s o n")
if descuento == "s":
    precio = precio * 0.9
    total_con_descuento += precio

#resultados

ahorro= total_sin_descuento-total_con_descuento
promedio= total_con_descuento/cant_productos

print("cliente", nombre)
print("el total sin descuento:", total_sin_descuento)
print("el total con descuento es:", total_con_descuento)
print("el ahorro total es de: ", ahorro)
print(f"el promedio es de: ${promedio:.2f}")