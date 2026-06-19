estudiantes = {}
lista_negra = {}

while True:

    print("1. Registrar estudiante")
    print("2. Buscar estudiante")
    print("3. Actualizar nombre de estudiante")
    print("4. Eliminar estudiante")
    print("5. Mostrar todos los estudiantes")
    print("6. Salir")
    print("7. Registrar estudiante en la lista negra ")
    
    op=input("Ingrese la opcion segun lo que desea realizar\n")
    if op == "1":

            while True:    
                rut=input("Ingrese el Rut del nuevo estudiante\n")
                if rut in estudiantes:
                    print("Ese rut ya se encuentra registrado, intente con otro")
                    continue
                else:
                    nombre=input("Ingrese el Nombre \n")
                    estudiantes [rut]=nombre
                    print("estudiante registrado correctamente")
                    
                    otro = input("Desea registrar otro alumno\n").lower()
                    if otro == "si":
                        continue
                    elif otro == "no":
                        break
              
    elif op == "2":
        while True:
            buscar = input("Ingrese el rut que desea buscar\n")
            encontrado = False
            for rut , nombre in estudiantes.items():
                if nombre.lower()==buscar.lower():
                    print(f"Rut:{rut} - Nombre: {nombre}")
                    encontrado= True
            if not encontrado:
                print("No se encuentra ningun estudiante con esos datos")
            buscar2 = input("¿Desea buscar otro nombre?\n")
            if buscar2 == "si":
                continue
            else:
                break
    elif op == "3":
        while True:
            rut = input("Ingresa el Rut del estudiante para actualizar\n")
            if rut in estudiantes:
                nuevo_nombre=input("Ingresa el nuevo nombre\n")
                estudiantes[rut] = nuevo_nombre
                print("Datos actualizado correctamente")

            actualiza = input("¡quieres actualizar otro nombre?")
            if actualiza == "si":
                continue
            else:
                break
    elif op == "4":
        while True:
            eliminar=input("Ingresa el rut que deseas eliminar\n")
            if rut in estudiantes:
                del estudiantes[rut]
                print("Estudiante eliminado correctamente")

            eliminar2=input("¿Quieres eliminar otro usuario?")
            if eliminar2 =="si":
                continue
            else:
                break

    elif op == "5":
        if len(estudiantes) == 0:
            print("no existen estudiantes registrados")
        else:
            for rut, nombre in estudiantes.items():
                print("Rut :",rut, "-", "Nombre :",nombre )

    elif op == "6":
        print("Cerrando programa")
        break
    elif op == "7":
        while True:    
                rut=input("Ingrese el Rut del estudiante\n")
                if rut is not estudiantes:
                    print("Estudiante no se encuentra registrado")
                    continue
                else:
                    nombre=input("Ingrese el Nombre \n")
                    lista_negra [rut]=nombre
                    print("estudiante registrado en la lista Negra correctamente")
                    
                    otro = input("Desea registrar otro alumno\n").lower()
                    if otro == "si":
                        continue
                    elif otro == "no":
                        break
        
    else:
        print("opcion invalida")



