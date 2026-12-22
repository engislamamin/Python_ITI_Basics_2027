#calculation lab

print("============Nour's calculator with function===============")

def show_Menu():
    print("1. Add ")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("e. Exit")

def get_option():
    option = input("Choose an option (1-4) and Enter e to exit: ")
    return option

def get_number():
    number1=float(input("Enter Number 1: "))
    number2=float(input("Enter Number 2 please if choose div enter n >0: "))
    return number1, number2




    

count =0
while True:
        show_Menu()
        menu=get_option()
        if menu == "e":
            print("Goodbye!")
            print(f"your used the calculations for {count -1}")
            break
        elif menu >= "1" and menu<="4":
            count=count+1
            number1 , number2 =get_number()
            # number1=float(input("Enter Number 1: "))
            # number2=float(input("Enter Number 2 please if choose div enter n >0: "))
            
            if menu == "1":
                print(f"Add = {number1} + {number2} = { number1 + number2}")
            elif menu == "2":
                print(f"Subtract = {number1} - {number2} = { number1 - number2}")
            elif menu == "3":
                print(f"Multiply = {number1} * {number2} = { number1 * number2}")
            elif menu == "4":
                if number2 <= 0:
                    print(" Do not diff by zreo please enter number > 0")
                    
                else:
                    print(f"Divide = {number1} / {number2} = { number1 / number2}")
            
        else:
            print("Invalid choice. Please select an option from 1 to 5.")