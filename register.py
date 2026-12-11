
def register_student():

    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")
    days = int(input("Enter Late Days: "))

    penalty = days * 10

    print("\nStudent Name:", name)
    print("Roll Number:", roll)
    print("Late Days:", days)
    print("Total Penalty: Rs.", penalty)

    f = open("bus.txt", "a")
    f.write(name + "," + roll + "," + str(days) + "," + str(penalty) + "\n")
    f.close()

    print("Registration Successful!")


def view_records():

    f = open("bus.txt", "r")
    print("\nStudent Records:")
    print(f.read())
    f.close()
