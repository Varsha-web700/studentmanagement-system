students = []

def add_student():
    name = input("Enter name: ")
    students.append(name)
    print("Student added!")

def view_students():
    print("Student List:")
    for s in students:
        print(s)

def delete_student():
    name = input("Enter name to delete: ")
    if name in students:
        students.remove(name)
        print("Deleted successfully!")
    else:
        print("Student not found")
while "True":
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        add_student()
    elif choice == '2':
        view_students()
    elif choice == '3':
        delete_student()
    elif choice == '4':
        break
    else:
        print("Invalid choice")