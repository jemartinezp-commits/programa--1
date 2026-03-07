# lista donde se guardarán todas las tareas
# cada tarea tendrá: [nombre_de_tarea, estado]
# estado = False (no completada) / True (completada)
Tareas = []

# bucle infinito para que el menú siga apareciendo
while True:

    # menú de opciones
    print("\n--- lista de tareas ---")
    print("1. Agregar tarea")
    print("2. Ver tareas")
    print("3. Eliminar tarea")
    print("4. Marcar como completada")
    print("5. Salir")

    # el usuario escribe una opción
    opcion = input("opcion: ")


    # OPCION 1: AGREGAR TAREA

    if opcion == "1":

        # pedir el nombre de la tarea
        tarea = input("nueva tarea: ")

        # agregamos la tarea a la lista
        # guardamos el nombre y el estado (False = no completada)
        Tareas.append([tarea, False])

        print("tarea agregada")

 
    # OPCION 2: VER TAREAS
  
    elif opcion == "2":

        # enumerate sirve para mostrar número y tarea
        # empieza desde 1 para que sea más fácil para el usuario
        for i, t in enumerate(Tareas, 1):

            # t[0] = nombre de la tarea
            # t[1] = estado (True o False)

            # si está completada mostramos ✔
            # si no, mostramos espacio vacío
            estado = "✔" if t[1] else " "

            # mostramos la tarea con su número y estado
            print(f"{i}. [{estado}] {t[0]}")

   
    # OPCION 3: ELIMINAR TAREA
 
    elif opcion == "3":

        # pedir el número de la tarea a eliminar
        idx = int(input("# a eliminar: "))

        # pop elimina el elemento de la lista
        # idx-1 porque las listas empiezan en 0
        Tareas.pop(idx - 1)

        print("tarea eliminada")

    
    # OPCION 4: MARCAR COMPLETADA

    elif opcion == "4":

        # pedir número de tarea
        idx = int(input("tarea completada #: "))

        # cambiamos el estado a True
        Tareas[idx - 1][1] = True

        print("tarea marcada como completada")

    # OPCION 5: SALIR

    elif opcion == "5":

        # break termina el ciclo while
        # y el programa se cierra
        print("saliendo...")
        break