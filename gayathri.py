import os

class StudentManagement:
    def __init__(self, filename="students.txt"):
        self.filename = filename
        self.students = {}  # Dictionary to store student data
        self.load_data()    # Load old data when program starts

    # ----------------- LOAD DATA FROM FILE -----------------
    def load_data(self):
        try:
            if os.path.exists(self.filename):
                with open(self.filename, "r") as file:
                    for line in file:
                        roll, name, m1, m2, m3 = line.strip().split(",")
                        self.students[roll] = {
                            "name": name,
                            "marks": [int(m1), int(m2), int(m3)]
                        }
        except Exception as e:
            print("Error loading file:", e)

    # ----------------- SAVE DATA TO FILE -----------------
    def save_data(self):
        try:
            with open(self.filename, "w") as file:
                for roll, data in self.students.items():
                    m1, m2, m3 = data["marks"]
                    file.write(f"{roll},{data['name']},{m1},{m2},{m3}\n")
        except Exception as e:
            print("Error saving file:", e)

    # ----------------- ADD NEW STUDENT -----------------
    def add_student(self):
        roll = input("Enter roll number: ")

        if roll in self.students:
            print("Student already exists!")
            return

        name = input("Enter student name: ")

        try:
            m1 = int(input("Enter mark 1: "))
            m2 = int(input("Enter mark 2: "))
            m3 = int(input("Enter mark 3: "))
        except:
            print("Marks must be numbers!")
            return

        self.students[roll] = {
            "name": name,
            "marks": [m1, m2, m3]
        }
        self.save_data()
        print("Student added successfully!")

    # ----------------- VIEW ALL STUDENTS -----------------
    def view_students(self):
        if not self.students:
            print("No students found!")
            return

        for roll, data in self.students.items():
            print(f"Roll: {roll}, Name: {data['name']}, Marks: {data['marks']}")

    # ----------------- SEARCH STUDENT -----------------
    def search_student(self):
        roll = input("Enter roll to search: ")
        if roll in self.students:
            print("Student found:", self.students[roll])
        else:
            print("No student with this roll number!")

    # ----------------- UPDATE STUDENT -----------------
    def update_student(self):
        roll = input("Enter roll to update: ")
        if roll not in self.students:
            print("Student not found!")
            return

        name = input("Enter new name: ")
        try:
            m1 = int(input("Enter new mark 1: "))
            m2 = int(input("Enter new mark 2: "))
            m3 = int(input("Enter new mark 3: "))
        except:
            print("Marks must be numbers!")
            return

        self.students[roll] = {"name": name, "marks": [m1, m2, m3]}
        self.save_data()
        print("Student updated!")

    # ----------------- DELETE STUDENT -----------------
    def delete_student(self):
        roll = input("Enter roll to delete: ")
        if roll in self.students:
            del self.students[roll]
            self.save_data()
            print("Student deleted!")
        else:
            print("Student not found!")

    # ----------------- FIND TOPPER -----------------
    def find_topper(self):
        if not self.students:
            print("No students available!")
            return

        topper = None
        highest_avg = 0

        for roll, data in self.students.items():
            avg = sum(data["marks"]) / 3
            if avg > highest_avg:
                highest_avg = avg
                topper = (roll, data["name"], avg)

        print("Topper:")
        print("Roll:", topper[0])
        print("Name:", topper[1])
        print("Average:", topper[2])


# ====================================================
# MAIN PROGRAM
# ====================================================
obj = StudentManagement()

while True:
    print("\n---- Student Management System ----")
    print("1. Add New Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Find Topper")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        obj.add_student()
    elif choice == "2":
        obj.view_students()
    elif choice == "3":
        obj.search_student()
    elif choice == "4":
        obj.update_student()
    elif choice == "5":
        obj.delete_student()
    elif choice == "6":
        obj.find_topper()
    elif choice == "7":
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Try again.")

