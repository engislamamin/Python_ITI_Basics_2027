#calculation lab

count =0
while True:
        print("\n=== Nour's calculator ===")
        print("1. Add ")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

        menu = int(input("Choose an option (1-5): "))
        if menu >= 1 and menu<=5:
            count=count+1
            if menu == 5:
                print("Goodbye!")
                print(f"your used the calculations for {count -1}")
                break
            number1=float(input("Enter Number 1: "))
            number2=float(input("Enter Number 2 please if choose div enter n >0: "))
            
            if menu == 1:
                print(f"Add = {number1} + {number2} = { number1 + number2}")
            elif menu == 2:
                print(f"Subtract = {number1} - {number2} = { number1 - number2}")
            elif menu == 3:
                print(f"Multiply = {number1} * {number2} = { number1 * number2}")
            elif menu == 4:
                if number2 <= 0:
                    print(" Do not diff by zreo please enter number > 0")
                    
                else:
                    print(f"Divide = {number1} / {number2} = { number1 / number2}")
            
        else:
            print("Invalid choice. Please select an option from 1 to 5.")



print("---------Program 2: Class List--------")
set_Students = {"Laila", "Omar", "Yara"}

while True:
    print("1. Add  student")
    print("2. Show  students")
    print("4. Remove  students")
    print("3. Exit")
   

    menu = int(input("Choose an option (1-4): "))

    if menu == 1:
        name = input("Enter student name to add: ")
        if not name:
            print("Please enter a valid name.")
        elif name in set_Students:
            print("Already in the class!")
        else:
            set_Students.add(name)
            print(f"{name} added to the class.")
    elif menu ==2:
        for name in sorted(set_Students):
            print(name)
        print("Number of students:", len(set_Students))
    elif menu ==3:
        print("Goodbye!")
        break
    elif menu == 4:
        name = input("Enter student name to remove: ")
        if name in set_Students:
            set_Students.remove(name)
            print(f"{name} removed from the class.")
        else:
            print("Student not found!")
    else:
        print("Invalid choice. Please select an option from 1 to 4.")
# print("---------Program 2: Class List--------")
# set_Student = {"Laila", "Omar", "Yara"}
# while True :
        
#         print("1. Add  student")
#         print("2. Show  students")
#         print("4. Remove  students")
#         print("3. Exit")
#         menu = int(input("Choose an option (1-4): "))
#         if menu >= 1 and menu<=5:
#                 if menu == 3:
#                         print("Goodbye!")
#                         break
#                 elif menu == 1:
#                         names= input("Enter Name student : ")
#                         for name in range(len(set_Student)):
#                                 if name == names:
#                                         print("Already in the class !")
#                                 else:
#                                         set_Student.add(names)
#                 elif menu == 2:
#                         for stu in set_Student:
#                                 print(stu)
#                         print(f"(then the number of students : {len(set_Student)}")
#                 else:
#                         names= input("Enter Name student : ")
#                         for name in range(len(set_Student)):
#                                 if name == names:
#                                         set_Student.remove(names)
#                                         print("This Student is Removed from system !")
#                                 else:
#                                         print("Student not found!")
#         else:
#                 print("Invalid choice. Please select an option from 1 to 4.")

#print("---------Program 2: Class List--------")
# list_Student = ["Laila", "Omar", "Yara"]
# set_Student = set()
# #for name in list_Student:
# #    set_Student.add(name)S

# while True :
#         print("1. Add  student")
#         print("2. Show  students")
#         print("4. Remove  students")
#         print("3. Exit")
#         menu = int(input("Choose an option (1-4): "))
#         if menu >= 1 and menu<=4:
#                 if menu == 3:
#                         print("Goodbye!")
#                         break
#                 elif menu == 1:
#                         names= input("Enter Name student : ")
#                         for name in list_Student:
#                                 if name == names:
#                                         print("Already in the class !")
#                                         break
#                                 else:
#                                     list_Student.append(names)
                        
                
#                 elif menu==4 :
#                     names= input("Enter Name student to remove : ")
#                     for name in list_Student:
#                         if name == names:
#                             list_Student.remove(names)
#                             print("This Student is Removed from system !")
#                             #for name in list_Student:
#                               #  set_Student.add(name)
                            
                            
#                         else:
#                             print("Student not found!")
#                             break
                        
                    
                            
                    
#                 elif menu == 2:
#                      for name in list_Student:
#                          set_Student.add(name)
#                      for stu in set_Student:
#                          print(stu)
#                      print(f"(then the number of students : {len(set_Student)}")

                     
#         else:
#                 print("Invalid choice. Please select an option from 1 to 4.")
                

                
                        



            


            

        
