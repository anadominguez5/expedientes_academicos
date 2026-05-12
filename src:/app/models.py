import sqlite3


def show_students():
    connection = sqlite3.connect("expedientes.db")

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM estudiantes")

    students = cursor.fetchall()

    print("\nLISTA DE ESTUDIANTES:\n")

    for student in students:
        print(student)

    connection.close()

def show_average_grades():
    connection = sqlite3.connect("expedientes.db")

    cursor = connection.cursor()

    cursor.execute("""
    SELECT estudiantes.nombre, AVG(notas.calificacion)
    FROM notas
    JOIN estudiantes
    ON estudiantes.id = notas.estudiante_id
    GROUP BY estudiantes.nombre
    """)

    averages = cursor.fetchall()

    print("\nMEDIA DE NOTAS:\n")

    for average in averages:
        print(average)

    connection.close()