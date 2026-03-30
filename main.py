
#Initialize Variables
studentList = []
option = None

#Menu
while option != "6":
    print(f"\n{"-"*20}Menu{"-"*20}")
    option = input("1. Register new student\n2. Show student's list\n3. Search student\n4. Update a student\n5. Delete student\n6. Exit\nYour Option: ") 

    if option == "1": #can't add another student if the student have the same name or id
        print("-"*50)
        print("You choosed option 1: Register new student")

        studentID = int(input("\nEnter the student's ID: ")) #can't break if another data type is entered, can't have another id in list
        studentFullName = input("Enter the student's full name: ")
        studentAge = int(input(f"Enter {studentFullName}'s age: ")) #can't break if another data type is entered
        studentCourse = input(f"Enter {studentFullName}'s course: ")
        state = True #modify later?
        
        student = {
                "id": studentID,
                "name": studentFullName,
                "age": studentAge,
                "course": studentCourse,
                "state": state
                }
        studentList.append(student)


    elif option == "2":
        if studentList:
            print("\nYou choosed option 2: Show Student's List")
            for idx, student in enumerate(studentList):
                print(f"{"-"*10} Student: #{idx+1} {"-"*10}")
                print(f"Student's ID: {student["id"]}\nStudent's Name: {student["name"]}\nStudent's Age: {student["age"]}\nStudent's Course: {student["course"]}")
                if student["state"]:
                    print("Student's State: Active")
                else:
                    print("Student's State: Inactive")
        else:
            print("\nThere's no students registered.")

    elif option == "3": #needs message in case student not found
        print("\nYou choosed option 3: Search Student")
        if studentList:
            nameForSearch = input("\nEnter the student's name you are searching: ") #needs to validate input in list and needs to search for name OR id 
            for student in studentList:
                if student["name"] == nameForSearch: #needs to search for name OR id 
                    print(f"Student's ID: {student["id"]}\nStudent's Name: {student["name"]}\nStudent's Age: {student["age"]}\nStudent's Course: {student["course"]}")
                    if student["state"]:
                        print("Student's State: Active")
                    else:
                        print("Student's State: Inactive")
        else:
            print("\nThere's no students registered.")


    elif option == "4":
        print("\nYou choosed option 4: Update a Student")
        nameForSearch = input("\nEnter the student's name you want to update: ") #needs to validate input in list and needs to search for name OR id 
        for student in studentList:
            if student["name"] == nameForSearch: #needs to search for name OR id 
                print("What do you want to change?")
                whatToChange = None
                while whatToChange != "5":
                    whatToChange = input("1. Student's Name\n2. Student's Age\n3.Student's Course\n4.Student's State\n5. Nothing (Leave)\nYour Option: ") #needs a better variable name
                    if whatToChange == "1":
                        newstudentName = input("Enter the new student's name: ")
                        student.update({"name": newstudentName})
                    elif whatToChange == "2":
                        newstudentAge = int(input("Enter the new student's age: "))#can't break if another data type is entered
                        student.update({"age": newstudentAge})
                    elif whatToChange == "3":
                        newstudentCourse = input("Enter the new student's course: ")
                        student.update({"course": newstudentCourse})
                    elif whatToChange == "4":
                        studentStateOptions = input("\n1.Active\n2.Inactive")
                        if studentStateOptions == "1":
                            newstudentState = True
                            student.update({"state": newstudentState})
                        elif studentStateOptions == "2":
                            newstudentState = False
                            student.update({"state": newstudentState})
                        else:
                            print("Wrong input, try again") #needs better message
                    elif whatToChange == "5":
                        print("leaving...")
                    else:
                        print("Enter a valid input")


    elif option == "5":
        print("\nYou choosed option 5: Delete Student")
        nameForSearch = input("\nEnter the student's name you want to delete: ") #needs to validate input in list and needs to search for name OR id 
        for idx, student in enumerate(studentList):
            if student["name"] == nameForSearch: #needs to search for name OR id 
                studentList.pop(idx)
    elif option == "6":
        print("Goodbye") #Better farewell or exit message
    else:
        print("Enter a valid input")