import sqlite3


def insert_test_data():
    connection = sqlite3.connect("expedientes.db")

    cursor = connection.cursor()

    estudiantes = [
        ("Ana", 20),
        ("Carlos", 22),
        ("Lucia", 21)
    ]

    cursor.executemany(
        "INSERT OR IGNORE INTO estudiantes (nombre, edad) VALUES (?, ?)",
        estudiantes
    )

    asignaturas = [
        ("Matemáticas",),
        ("Programación",),
        ("Bases de Datos",)
    ]

    cursor.executemany(
        "INSERT INTO asignaturas (nombre) VALUES (?)",
        asignaturas
    )

    notas = [
        (1, 1, 8.5),
        (1, 2, 9.0),
        (2, 1, 6.5),
        (3, 3, 7.8)
    ]

    cursor.executemany(
        """
        INSERT INTO notas
        (estudiante_id, asignatura_id, calificacion)
        VALUES (?, ?, ?)
        """,
        notas
    )

    connection.commit()
    connection.close()

    print("Datos insertados correctamente")