# Problema 5 - Calculo de horas trabajadas por un equipo
# Curso: Fundamentos de Programacion - UNAD
# Estudiante: Andres Felipe Diaz Leon
# Grupo: 40003B_2204

# Matriz: [Nombre del recurso, lunes, martes, miercoles, jueves, viernes]
empleados = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Laura", 9, 9, 8, 8, 8],
    ["Andres", 7, 7, 7, 7, 7],
    ["Maria", 10, 9, 9, 9, 8]
]


def calcular_jornada(empleado):
    """
    Recibe una fila de la matriz y devuelve:
    - el total de horas trabajadas de lunes a viernes
    - la clasificacion de la jornada laboral
    """
    total_horas = sum(empleado[1:6])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


def mostrar_informe(matriz_empleados):
    """Recorre la matriz y muestra el resumen de cada recurso."""
    print("\n===== INFORME DE HORAS SEMANALES =====")

    for empleado in matriz_empleados:
        total, clasificacion = calcular_jornada(empleado)

        print("--------------------------------------")
        print("Empleado:", empleado[0])
        print("Total de horas:", total)
        print("Clasificacion:", clasificacion)

    print("--------------------------------------")


# Ejecucion principal del programa
if __name__ == "__main__":
    mostrar_informe(empleados)
