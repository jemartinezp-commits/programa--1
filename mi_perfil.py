# mi_perfil.py
# Este programa pide datos personales y muestra una tarjeta de presentación

#los comentarios python los ignora y solo lo usare para explicar que hace cada parte del codigo


# Pedimos los datos al usuario
#input()muestra un mensaje en pantalla donde el usuario puede o debe escribir algo


nombre = input("Ingresa tu nombre: ")

#en este caso input()tiene la variable "nombre" y lo que el usuario escriba se guarda en la variable nombre
#lo mismo pasa con las demas 

edad = input("Ingresa tu edad: ")
ciudad = input("Ingresa tu ciudad: ")
hobby = input("Ingresa tu hobby favorito: ")





#en este caso el print()va a imprimir lo que escribimos dentro por ejemplo " nombre: " o "años"
# la f nos permite insertar variables dentro de un string
# y lo que sale en {} es la variable llamada "nombre" pero lo que va a imprimir fue el valor que le dimos antes cuando nos pidio escribir algo
# la "\n" hace un salto de Linea para que el texto se imprima en una linea mas abajo.



 # Mostramos la tarjeta de presentación
print("\n--- TARJETA DE PRESENTACIÓN ---")
print(f"Nombre : {nombre}")
print(f"Edad   : {edad} años")
print(f"Ciudad : {ciudad}")
print(f"Hobby  : {hobby}")
print("-------------------------------")
