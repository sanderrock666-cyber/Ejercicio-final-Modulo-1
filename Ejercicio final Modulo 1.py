def registrar_estudiante():
    print("\n     Registro de estudiante    ")
    
    nombre = input("Ingrese el nombre del estudiante: ")
    
    edad = int(input("Ingrese la edad del estudiante: "))
    while edad <= 0:
        edad = int(input("Edad inválida. Intente nuevamente: "))
    
    n1 = float(input("Ingrese la nota 1 (0.0 a 5.0): "))
    while n1 < 0 or n1 > 5:
        n1 = float(input("Nota inválida. Intente nuevamente: "))

    n2 = float(input("Ingrese la nota 2 (0.0 a 5.0): "))
    while n2 < 0 or n2 > 5:
        n2 = float(input("Nota inválida. Intente nuevamente: "))

    n3 = float(input("Ingrese la nota 3 (0.0 a 5.0): "))
    while n3 < 0 or n3 > 5:
        n3 = float(input("Nota inválida. Intente nuevamente: "))

    return nombre, edad, n1, n2, n3


def calcular_promedio(n1, n2, n3):
    return (n1 + n2 + n3) / 3


def evaluar_estado(promedio):
    if promedio >= 4.0:
        return "Aprobado"
    elif promedio >= 3.0:
        return "En recuperación"
    else:
        return "Reprobado"


total_estudiantes = 0
suma_promedios = 0
registro_general = ""   

contador = 1

while True:
    print("\n     BIENVENIDO A L SISTEMA DE GESTIÓN DE ESTUDIANTES      ")
    print("1. Registrar estudiante")
    print("2. Mostrar todos los estudiantes")
    print("3. Salir")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre, edad, n1, n2, n3 = registrar_estudiante()

        promedio = calcular_promedio(n1, n2, n3)
        estado = evaluar_estado(promedio)

        print("\n      RESULTADO DEL ESTUDIANTE       ")
        print("Nombre:", nombre)
        print("Edad:", edad, "años")
        print("Nota 1:", n1)
        print("Nota 2:", n2)
        print("Nota 3:", n3)
        print("Promedio:", promedio)
        print("Estado académico:", estado)

        print(contador, ". ", nombre, " - Edad: ", edad, " - Promedio: ", promedio, " - Estado: ", estado)
        contador += 1

        suma_promedios += promedio
        total_estudiantes += 1

    elif opcion == "2":
        print("\n      LISTADO DE ESTUDIANTES     ")
        if total_estudiantes == 0:
            print("No hay estudiantes registrados.")
        else:
            print(registro_general)

    elif opcion == "3":
        print("\n      RESUMEN FINAL      ")
        print("Total de estudiantes registrados:", total_estudiantes)

        if total_estudiantes > 0:
            promedio_general = suma_promedios / total_estudiantes
            print("Promedio general del grupo:", promedio_general)
        else:
            print("No se registraron estudiantes.")

        print("Saliendo del sistema...")
        break

    else:
        print("Opción no válida. Intente nuevamente.")