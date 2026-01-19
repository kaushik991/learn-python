import sqlite3

def create_database():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL,
        grade TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()

def add_student():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    grade = input("Enter student grade: ")
    cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", (name, age, grade))
    conn.commit()
    print("Student added successfully!")
    conn.close()

def view_students():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    if rows:
        print("\nID | Name | Age | Grade")
        print("-" * 30)
        for row in rows:
            print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]}")
    else:
        print("No students found!")
    conn.close()

def update_student():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    student_id = int(input("Enter student ID to update: "))
    new_name = input("Enter new name: ")
    new_age = int(input("Enter new age: "))
    new_grade = input("Enter new grade: ")
    cursor.execute("UPDATE students SET name = ?, age = ?, grade = ? WHERE id = ?", 
                   (new_name, new_age, new_grade, student_id))
    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student ID not found!")
    conn.commit()
    conn.close()

def delete_student():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    student_id = int(input("Enter student ID to delete: "))
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student ID not found!")
    conn.commit()
    conn.close()

def main():
    create_database()
    while True:
        print("\nStudent Management System")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
