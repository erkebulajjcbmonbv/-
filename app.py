import sqlite3

# БД қосылу (файл автоматты түрде жасалады)

conn = sqlite3.connect("students.db")

cursor = conn.cursor()

# Кесте құру

cursor.execute("""

CREATE TABLE IF NOT EXISTS students (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT,

    age INTEGER,

    email TEXT

)

""")

conn.commit()

def add_student():

    name = input("Аты: ")

    age = int(input("Жасы: "))

    email = input("Email: ")

    cursor.execute("INSERT INTO students(name, age, email) VALUES (?, ?, ?)",

                   (name, age, email))

    conn.commit()

    print("✅ Қосылды")

def show_students():

    cursor.execute("SELECT * FROM students")

    rows = cursor.fetchall()

    print("\nID | NAME | AGE | EMAIL")

    for r in rows:

        print(f"{r[0]} | {r[1]} | {r[2]} | {r[3]}")

def update_student():

    id = int(input("ID: "))

    name = input("Жаңа аты: ")

    age = int(input("Жаңа жасы: "))

    email = input("Жаңа email: ")

    cursor.execute(

        "UPDATE students SET name=?, age=?, email=? WHERE id=?",

        (name, age, email, id)

    )

    conn.commit()

    print("✅ Жаңартылды")

def delete_student():

    id = int(input("ID: "))

    cursor.execute("DELETE FROM students WHERE id=?", (id,))

    conn.commit()

    print("✅ Өшірілді")

# Меню

while True:

    print("\n1-Қосу  2-Көру  3-Жаңарту  4-Өшіру  0-Шығу")

    choice = input("Таңдау: ")

    if choice == "1":

        add_student()

    elif choice == "2":

        show_students()

    elif choice == "3":

        update_student()

    elif choice == "4":

        delete_student()

    elif choice == "0":

        print("Шығу...")

        break

    else:

        print("Қате!")

conn.close()
