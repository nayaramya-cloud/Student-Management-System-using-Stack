# STUDENT MANAGEMENT SYSTEM USING STACK
# Data Structures Assignment

# --------------------------------
# 1. STUDENT CLASS
# --------------------------------

class Student:

    def __init__(self, roll_no, name, age, course, cgpa):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.course = course
        self.cgpa = cgpa

    def display(self):
        print("--------------------------------")
        print("Roll Number :", self.roll_no)
        print("Name        :", self.name)
        print("Age         :", self.age)
        print("Course      :", self.course)
        print("CGPA        :", self.cgpa)
        print("--------------------------------")


# --------------------------------
# 2. STACK IMPLEMENTATION
# --------------------------------

class Stack:

    MAX_SIZE = 50

    def __init__(self):
        self.items = []

    # Check whether stack is empty
    def isEmpty(self):
        return len(self.items) == 0

    # Check whether stack is full
    def isFull(self):
        return len(self.items) >= self.MAX_SIZE

    # Push operation
    def push(self, student):
        if self.isFull():
            return False

        self.items.append(student)
        return True

    # Pop operation
    def pop(self):
        if self.isEmpty():
            return None

        return self.items.pop()

    # Peek operation
    def peek(self):
        if self.isEmpty():
            return None

        return self.items[-1]

    # Clear stack using pop operation
    def clear(self):
        while not self.isEmpty():
            self.pop()


# --------------------------------
# 3. CREATE TWO STACKS
# --------------------------------

main_stack = Stack()
history_stack = Stack()


# --------------------------------
# 4. DISPLAY CURRENT TOP
# --------------------------------

def show_current_top():

    top_student = main_stack.peek()

    if top_student is None:
        print("Current top: Stack is empty")
    else:
        print("Current top:",
              top_student.roll_no,
              top_student.name)


# --------------------------------
# 5. SEARCH BY ROLL NUMBER
# --------------------------------

def search_student(roll_no):

    temp_stack = Stack()
    found_student = None

    # Pop students into temporary stack
    while not main_stack.isEmpty():

        student = main_stack.pop()

        if student.roll_no == roll_no:
            found_student = student

        temp_stack.push(student)

    # Restore original stack
    while not temp_stack.isEmpty():
        main_stack.push(temp_stack.pop())

    return found_student


# --------------------------------
# 6. CHECK DUPLICATE ROLL NUMBER
# --------------------------------

def roll_number_exists(roll_no):

    # Check main stack
    if search_student(roll_no) is not None:
        return True

    # Check history stack using temporary stack
    temp_stack = Stack()
    found = False

    while not history_stack.isEmpty():

        student = history_stack.pop()

        if student.roll_no == roll_no:
            found = True

        temp_stack.push(student)

    # Restore history stack
    while not temp_stack.isEmpty():
        history_stack.push(temp_stack.pop())

    return found


# --------------------------------
# 7. ADD STUDENT
# --------------------------------

def add_student():

    print("\n--- ADD STUDENT ---")

    if main_stack.isFull():
        print("Main stack is full!")
        return

    try:
        roll_no = int(input("Enter Roll Number: "))

        if roll_no <= 0:
            print("Roll number must be positive.")
            return

        if roll_number_exists(roll_no):
            print("Error: Duplicate Roll Number!")
            return

        name = input("Enter Name: ").strip()

        if not name:
            print("Name cannot be empty.")
            return

        age = int(input("Enter Age: "))

        if age <= 0:
            print("Age must be positive.")
            return

        course = input("Enter Course/Branch: ").strip()

        if not course:
            print("Course cannot be empty.")
            return

        cgpa = float(input("Enter CGPA: "))

        if not 0.0 <= cgpa <= 10.0:
            print("CGPA must be between 0 and 10.")
            return

        student = Student(
            roll_no, name, age, course, cgpa
        )

        # Push student onto main stack
        if main_stack.push(student):
            print("\nStudent added successfully!")
            show_current_top()

    except ValueError:
        print("Invalid input! Please enter correct values.")


# --------------------------------
# 8. REMOVE LAST-ADDED STUDENT
# --------------------------------

def remove_student():

    print("\n--- REMOVE STUDENT ---")

    if main_stack.isEmpty():
        print("Stack is empty. No student to remove.")
        return

    if history_stack.isFull():
        print("History stack is full. Cannot save deletion.")
        return

    # Pop student from main stack
    student = main_stack.pop()

    # Push removed student onto history stack
    history_stack.push(student)

    print("Removed student:", student.roll_no, student.name)
    print("Student saved in history.")
    show_current_top()


# --------------------------------
# 9. VIEW MOST RECENT STUDENT
# --------------------------------

def view_recent_student():

    print("\n--- MOST RECENT STUDENT ---")

    student = main_stack.peek()

    if student is None:
        print("Stack is empty.")
    else:
        student.display()


# --------------------------------
# 10. DISPLAY ALL STUDENTS
# --------------------------------

def display_all_students():

    print("\n--- ALL STUDENTS ---")

    if main_stack.isEmpty():
        print("No student records available.")
        return

    temp_stack = Stack()

    # Move records to temporary stack
    while not main_stack.isEmpty():

        student = main_stack.pop()

        student.display()

        temp_stack.push(student)

    # Restore original stack
    while not temp_stack.isEmpty():
        main_stack.push(temp_stack.pop())


# --------------------------------
# 11. UNDO LAST DELETE
# --------------------------------

def undo_delete():

    print("\n--- UNDO LAST DELETE ---")

    if history_stack.isEmpty():
        print("No deleted student available to restore.")
        return

    if main_stack.isFull():
        print("Main stack is full. Cannot restore student.")
        return

    # Pop student from history stack
    student = history_stack.pop()

    # Push student back onto main stack
    main_stack.push(student)

    print("Undo successful!")
    print("Restored student:", student.roll_no, student.name)

    show_current_top()


# --------------------------------
# 12. MAIN MENU
# --------------------------------

def main():

    while True:

        print("\n================================")
        print(" STUDENT MANAGEMENT SYSTEM")
        print("       STACK BASED")
        print("================================")

        print("1. Add Student")
        print("2. Remove Last-Added Student")
        print("3. View Most Recently Added Student")
        print("4. Display All Students")
        print("5. Search Student by Roll Number")
        print("6. Undo Last Delete")
        print("7. Exit")

        print("================================")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_student()

            elif choice == 2:
                remove_student()

            elif choice == 3:
                view_recent_student()

            elif choice == 4:
                display_all_students()

            elif choice == 5:

                try:
                    roll_no = int(input("Enter Roll Number to Search: "))

                    student = search_student(roll_no)

                    if student is not None:
                        print("Student Found!")
                        student.display()
                    else:
                        print("Student not found.")

                except ValueError:
                    print("Enter a valid roll number.")

            elif choice == 6:
                undo_delete()

            elif choice == 7:

                # Clear both stacks
                main_stack.clear()
                history_stack.clear()

                print("All stacks cleared.")
                print("Thank you for using the system!")
                break

            else:
                print("Invalid choice! Select between 1 and 7.")

        except ValueError:
            print("Invalid input! Enter a number between 1 and 7.")


# --------------------------------
# 13. PROGRAM EXECUTION
# --------------------------------

if __name__ == "__main__":
    main()