import time
import random

def crear_y_mostrar_tabla():
    """Crear tabla de 500 alumnos x 5 materias"""
    
    n_students = 500
    n_subjects = 5
    
    print("Generando 500 alumnos con 5 materias...\n")
    
    # Crear la matriz [Alumno][Materia]
    start = time.time()
    calificaciones = []
    for alumno in range(n_students):
        fila = []
        for materia in range(n_subjects):
            fila.append(round(random.uniform(60, 100), 2))
        calificaciones.append(fila)
    tiempo = time.time() - start
    
    # Mostrar la tabla
    print("           Materia 1   Materia 2   Materia 3   Materia 4   Materia 5")
    print("-" * 75)
    
    for i in range(n_students):
        print(f"Alumno {i+1:3d}    {calificaciones[i][0]:6.2f}      {calificaciones[i][1]:6.2f}      {calificaciones[i][2]:6.2f}      {calificaciones[i][3]:6.2f}      {calificaciones[i][4]:6.2f}")
    
    print("-" * 75)
    print(f"\nTotal: {n_students} alumnos x {n_subjects} materias = {n_students * n_subjects} calificaciones")
    print(f"Tiempo de generación: {tiempo:.6f} segundos")
    print(f"\nAcceso a calificación: calificaciones[alumno][materia]")
    print(f"Ejemplo: Alumno 321, Materia 5 = calificaciones[320][4] = {calificaciones[320][4]:.2f}")

if __name__ == "__main__":
    crear_y_mostrar_tabla()