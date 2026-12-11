'''1.STUDENT RESULT MANAGEMENT SYSTEM
Scenario:
A college examination department wants to automate the process of generating student results. The staff should be able to
enter student details, calculate marks, determine grades, and display a complete report card using a menu-driven application.
Develop a Python program using multiple user-defined functions and a menu-driven approach to perform the following operations.
MENU
1. Add Student Details
2. Calculate Total Marks
3. Calculate Percentage
4. Find Grade
5. Display Complete Result
6. Find Highest Subject Mark
7. Find Lowest Subject Mark
8. Exit
Functional Requirements
1. Add Student Details
   * Student Name
   * Roll Number
   * Marks of 5 Subjects
2. Calculate Total Marks
3. Calculate Percentage
4. Find Grade
5. Display Complete Result
6. Find Highest Subject Mark
7. Find Lowest Subject Mark
8. Exit
Grade Criteria
Percentage        Grade
90 - 100          A+
80 - 89           A
70 - 79           B
60 - 69           C
50 - 59           D
Below 50          Fail
Constraints
* Marks should be between 0 and 100.
* Display an appropriate message for invalid marks.
* The program should continue until the user chooses Exit.
Sample Input / Output
*** STUDENT RESULT MANAGEMENT ***
1. Add Student Details
2. Calculate Total Marks
3. Calculate Percentage
4. Find Grade
5. Display Result
6. Find Highest Mark
7. Find Lowest Mark
8. Exit
Enter Choice : 1
Enter Student Name : Ajay
Enter Roll Number : 101
Enter Mark 1 : 78
Enter Mark 2 : 85
Enter Mark 3 : 92
Enter Mark 4 : 88
Enter Mark 5 : 77
Student details added successfully.
Enter Choice : 2
Total Marks = 420
Enter Choice : 3
Percentage = 84.0
Enter Choice : 4
Grade = A
Enter Choice : 6
Highest Mark = 92
Enter Choice : 7
Lowest Mark = 77
Enter Choice : 5
----------- RESULT CARD -----------
Name        : Ajay
Roll Number : 101
Marks
Subject 1 : 78
Subject 2 : 85
Subject 3 : 92
Subject 4 : 88
Subject 5 : 77
Total Marks : 420
Percentage  : 84.0
Grade       : A
Highest Mark: 92
Lowest Mark : 77
Enter Choice : 8
Thank You. Program Terminated.
Important Instructions
1. The solution must be developed using multiple user-defined functions.
2. Use appropriate parameters wherever data needs to be passed between functions.
3. Use return statements wherever a function needs to send a result back to the caller.
4. Avoid using unnecessary global variables.
5. Implement the application using a menu-driven approach.
6. Perform proper input validation.
7. Write meaningful function names and maintain proper code readability.'''


def add_student():
    name = input("Enter Student name:")
    roll_no = int(input("Enter Roll no. :"))
    marks = []

    for i in range(5):
        mark = int(input("Enter marks of Subject " + str(i + 1) + ":"))

        if mark >= 0 and mark <= 100:
            marks.append(mark)
        else:
            print("Invalid marks!! Marks should be between 0 and 100")
            return None, None, None

    print("Student details added successfully!!")
    return name, roll_no, marks


def total_marks(marks):
    total = sum(marks)
    return total


def calculate_perc(total):
    percentage = total / 5
    return percentage


def cal_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"


def display_result(name, roll_no, marks, total, percentage, grade):
    print("====== Result Card ======")
    print("Name:", name)
    print("Roll no. :", roll_no)

    print("Marks")
    for i in range(5):
        print("Subject", i + 1, ":", marks[i])

    print("Total marks:", total)
    print("Percentage:", percentage)
    print("Grade:", grade)

    highest = max(marks)
    lowest = min(marks)

    print("Highest marks:", highest)
    print("Lowest marks:", lowest)


def highest_marks(marks):
    highest = max(marks)
    return highest


def lowest_marks(marks):
    lowest = min(marks)
    return lowest

name = None
roll_no = None
marks = None
total = None
percentage = None
grade = None

while True:

    print("\n*** STUDENT RESULT MANAGEMENT ***")
    print("1. Add Student Details")
    print("2. Calculate Total Marks")
    print("3. Calculate Percentage")
    print("4. Find Grade")
    print("5. Display Result")
    print("6. Find Highest Mark")
    print("7. Find Lowest Mark")
    print("8. Exit")

    choice = int(input("Enter Choice:"))

    match choice:

        case 1:
            name, roll_no, marks = add_student()

        case 2:
            total = total_marks(marks)
            print("Total marks:", total)

        case 3:
            percentage = calculate_perc(total)
            print("Percentage:", percentage)

        case 4:
            grade = cal_grade(percentage)
            print("Grade:", grade)

        case 5:
            display_result(name, roll_no, marks, total, percentage, grade)

        case 6:
            result = highest_marks(marks)
            print("Highest marks:", result)

        case 7:
            result = lowest_marks(marks)
            print("Lowest marks:", result)

        case 8:
            print("Thank You. Program Terminated.")
            break

        case _:
            print("Invalid Choice!!")

'''
while True:
  print("*** STUDENT RESULT MANAGEMENT ***")
  print("1. Add Student Details")
  print("2. Calculate Total Marks")
  print("3. Calculate Percentage")
  print("4. Find Grade")
  print("5. Display Result")
  print("6. Find Highest Mark")
  print("7. Find Lowest Mark")
  print("8. Exit")

  choice=int(input("Enter Choice:"))
  match choice:
    case 1:
        def add_student():  
          name=input("Enter Student name:")
          roll_no=int(input("Enter Roll no. :"))
          marks=[]
          for i in range(5):
             mark=int(input("Enter marks of Subject"+str(i+1)+":"))
             if mark>=0 and mark<=100:
                marks.append(mark)
             else:
                print("Invalid marks!!Marks should be between 0 and 100")
                return
          print("Student details added successfully!!")    
          return name ,roll_no ,marks
        name, roll_no, marks = add_student()
    case 2:
        def total_marks(marks):
           total=sum(marks)
           return(total)
        total=total_marks(marks)
        print("Total marks:",total)       
    case 3:
        def calculate_perc(total):
           percentage=total/5
           return(percentage)
        percentage=calculate_perc(total)
        print("Percentage:",percentage)   
    case 4:
        def cal_grade(percentage):
            if percentage>=90 and percentage<=100 :
               return "A+"
            elif percentage>=80 and percentage<=89 :
               return "A"
            elif percentage>=70 and percentage<=79 :
               return "B"
            elif percentage>=60 and percentage<=69 :
               return "C"
            elif percentage>=50 and percentage<=59 :
                return "D"
            elif percentage<50 :
               return "Fail"
        grade=cal_grade(percentage)
        print(grade)    
    case 5:
        def display_result(name, roll_no, marks, total, percentage, grade):
           print("====== Result Card ======")
           print("Name:",name) 
           print("Roll no. :",roll_no) 


           print("Marks")
           for i in range(5):
               print("Subject", i + 1, ":", marks[i])

           print("Total marks:",total)
           print("Percentage:",percentage)
           print("Grade:",grade)

           highest=max(marks)
           lowest=min(marks)    

           print("Highest marks:",highest)
           print("Lowest marks:",lowest)

        display_result(name, roll_no, marks, total, percentage, grade)   
    case 6:
        def highest_marks(marks):
           highest=max(marks)
           return(highest)
        result=highest_marks(marks)
        print("Highest marks:",result)
    case 7:
            def lowest_marks(marks):
               lowest=min(marks)
               return(lowest)
            result=lowest_marks(marks)
            print("Lowest marks:",result)  
    case 8:
            print("Thank You. Program Terminated.")
            break'''
          
    
      