
import register

while True:

    print(" PLACEMENT CELL PENALTY CALCULATOR")
    print("1. Register Student")
    print("2. View Student Records")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        register.register_student()

    elif choice == "2":
        register.view_records()

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid Choice!")
