# REQUISITOS DEL CLIENTE:
# 1. Solicitar dos números al usuario
# 2. Mostrar menú con las operaciones disponibles (suma, resta, multiplicación, división)
# 3. Permitir al usuario seleccionar una operación
# 4. Realizar la operación seleccionada
# 5. Validar que no se divida entre cero
# 6. Mostrar el resultado de la operación

while True:
    try:
        primero_numero = int(input("ingrese el primer numero ;-;"))
        segundo_numero = int(input("ingrese el segundo numero :v"))
    except ValueError:
        print("Error: Debes ingresar números válidos, no texto o símbolos :,v")
        continue

    print("selecciona una operacion")
    print("estas son las opciones disponibles")
    print("suma +")
    print("resta -")
    print("multiplicacion *")
    print("division /")
    operacion = input("ingresa el simbolo de la operacion que quieres (-o-)")

    if operacion == "+":
        print(f"Resultado: {primero_numero + segundo_numero}")
    elif operacion == "-":
        print(f"Resultado: {primero_numero - segundo_numero}")
    elif operacion == "*":
        print(f"Resultado: {primero_numero * segundo_numero}")
    elif operacion == "/":
        if segundo_numero == 0:
            print("Error: No se puede dividir entre cero :,v")
        else:
            print(f"Resultado: {primero_numero / segundo_numero}")
    else:
        print("La operacion ingresada no es valida :,v")

    continuar = input("\n¿Deseas hacer otra operación? (si/no): ").lower()
    if continuar != "si":
        print("¡Gracias por usar la calculadora! :D")
        break







# primer_numero=  None
# aegundo_numero= None


# def pedir_numeros():
#     pass
# #luego debemos preguntarle que tipo de operacion quiere realizar

# def mostrar_menu():
#     pass

# def suma():
#     pass

# def resta():
#     pass

# def multiplicacion():
#     pass

# def division():
#     pass
