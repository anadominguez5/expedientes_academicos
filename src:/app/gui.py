import tkinter as tk
import sqlite3
import matplotlib.pyplot as plt


def get_students():
    connection = sqlite3.connect("expedientes.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM estudiantes")
    students = cursor.fetchall()

    connection.close()
    return students


def get_average_grades():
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

    connection.close()
    return averages


def add_student(name, age):
    connection = sqlite3.connect("expedientes.db")
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO estudiantes (nombre, edad) VALUES (?, ?)",
        (name, age)
    )

    connection.commit()
    connection.close()


def start_gui():
    window = tk.Tk()

    window.title("Expedientes académicos")

    window.geometry("700x650")

    title = tk.Label(
        window,
        text="Aplicación de expedientes académicos",
        font=("Arial", 16)
    )

    title.pack(pady=20)

    result_box = tk.Text(window, height=15, width=70)

    result_box.pack(pady=10)

    def show_students():
        result_box.delete("1.0", tk.END)

        students = get_students()

        result_box.insert(tk.END, "LISTA DE ESTUDIANTES:\n\n")

        for student in students:
            result_box.insert(tk.END, f"{student}\n")

    def show_averages():
        result_box.delete("1.0", tk.END)

        averages = get_average_grades()

        result_box.insert(tk.END, "MEDIA DE NOTAS:\n\n")

        for average in averages:
            result_box.insert(tk.END, f"{average}\n")

    def show_graph():
        averages = get_average_grades()

        names = []
        grades = []

        for average in averages:
            names.append(average[0])
            grades.append(average[1])

        plt.bar(names, grades)

        plt.title("Media de notas")

        plt.xlabel("Estudiantes")

        plt.ylabel("Nota media")

        plt.show()

    def create_student():
        name = name_entry.get()
        age = age_entry.get()

        if name and age:
            add_student(name, int(age))

            result_box.delete("1.0", tk.END)

            result_box.insert(
                tk.END,
                f"Estudiante {name} añadido correctamente"
            )

            name_entry.delete(0, tk.END)
            age_entry.delete(0, tk.END)

    students_button = tk.Button(
        window,
        text="Mostrar estudiantes",
        command=show_students
    )

    students_button.pack(pady=5)

    averages_button = tk.Button(
        window,
        text="Mostrar medias",
        command=show_averages
    )

    averages_button.pack(pady=5)

    graph_button = tk.Button(
        window,
        text="Mostrar gráfico",
        command=show_graph
    )

    graph_button.pack(pady=5)

    name_label = tk.Label(window, text="Nombre estudiante")
    name_label.pack()

    name_entry = tk.Entry(window)
    name_entry.pack()

    age_label = tk.Label(window, text="Edad estudiante")
    age_label.pack()

    age_entry = tk.Entry(window)
    age_entry.pack()

    add_button = tk.Button(
        window,
        text="Añadir estudiante",
        command=create_student
    )

    add_button.pack(pady=10)

    window.mainloop()