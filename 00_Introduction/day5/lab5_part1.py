#calculation lab
from camelcase import CamelCase
c=CamelCase()

print("============Nour's calculator with function===============")
def show_Menu():
    print("a. Add ")
    print("s. Subtract")
    print("m. Multiply")
    print("d. Divide")
    print("e. Exit")
def get_option():
    # c=CamelCase()
    # s="Choose an option  and Enter e to exit: "
    option = input("Choose an option  and Enter e to exit: ")
    return option
def get_number():
    number1=float(input("Enter Number 1: "))
    number2=float(input("Enter Number 2 please if choose div enter n >0: "))
    return number1, number2
def process_option(option):  
     if option == "e":
        print("Goodbye!")
        #print(f"your used the calculations for {count -1}")    
     elif option >= "1" and option<="4":
        number1 , number2 =get_number()
                # number1=float(input("Enter Number 1: "))
                # number2=float(input("Enter Number 2 please if choose div enter n >0: "))        
     if option == "1":
        print(f"Add = {number1} + {number2} = { number1 + number2}")
     elif option == "2":
        print(f"Subtract = {number1} - {number2} = { number1 - number2}")
     elif option == "3":
        print(f"Multiply = {number1} * {number2} = { number1 * number2}")
     elif option == "4":
        if number2 <= 0:
            print(" Do not diff by zreo please enter number > 0")             
        else:
            print(f"Divide = {number1} / {number2} = { number1 / number2}")      
     else:
         s="Invalid choice. Please select an option (1-4) and Enter e to exit:"
         print(c.hump(s))
count =0
show_Menu()
optins=get_option()
while optins !="e":
        process_option(optins)
        show_Menu()
        optins=get_option()
        
