# Student Record Manager

# Global list to store student records
students = []

# 1.Function to display menu
def displayMenu():
    print("\n----- Student Record Manager -----")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student by ID")
    print("4. Show Statistics")
    print("5. Save to File")
    print("6. Load from File")
    print("7. Exit")

# 2.Function to add student
def addStudent():
    sid = input("Enter Student ID: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    
    while True:
        marks = float(input("Enter Marks (0-100): "))
        if 0 <= marks <= 100:
            break
        else:
            print("Invalid marks! Enter between 0-100.")
    
    student = {
        "id": sid,
        "name": name,
        "age": age,
        "marks": marks
    }
    
    students.append(student)
    print("Student added successfully.")

# 3.Function to display all students
def displayStudents():
    if not students:
        print("No records found.")
        return
    
    print("\nID\tName\tAge\tMarks")
    print("---------------------------------")
    
    for s in students:
        print(f"{s['id']}\t{s['name']}\t{s['age']}\t{s['marks']}")

# 4.Function to search student
def searchStudent():
    sid = input("Enter Student ID to search: ")
    
    for s in students:
        if s["id"] == sid:
            print("Student Found:")
            print(s)
            return
    
    print("Student not found.")

# 5.Function to calculate statistics
def calculateStatistics():
    if not students:
        print("No data available.")
        return
    
    marks_list = [s["marks"] for s in students]
    
    highest = max(marks_list)
    lowest = min(marks_list)
    average = sum(marks_list) / len(marks_list)
    
    print("Highest Marks:", highest)
    print("Lowest Marks:", lowest)
    print("Average Marks:", round(average, 2))

# 6.Function to save to file
def saveToFile():
    with open("students.txt", "w") as file:
        for s in students:
            line = f"{s['id']},{s['name']},{s['age']},{s['marks']}\n"
            file.write(line)
    print("Data saved to file.")

# 7.Function to load from file
def loadFromFile():
    try:
        with open("students.txt", "r") as file:
            students.clear()
            for line in file:
                sid, name, age, marks = line.strip().split(",")
                
                student = {
                    "id": sid,
                    "name": name,
                    "age": int(age),
                    "marks": float(marks)
                }
                
                students.append(student)
        
        print("Data loaded successfully.")
    
    except FileNotFoundError:
        print("File not found.")

# 8.Main program loop
while True:
    displayMenu()
    choice = input("Enter your choice: ")
    
    if choice == "1":
        addStudent()
    elif choice == "2":
        displayStudents()
    elif choice == "3":
        searchStudent()
    elif choice == "4":
        calculateStatistics()
    elif choice == "5":
        saveToFile()
    elif choice == "6":
        loadFromFile()
    elif choice == "7":
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Try again.")