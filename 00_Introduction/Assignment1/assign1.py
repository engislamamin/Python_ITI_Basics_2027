
print("---------Task 1: Student Grade Calculator--------")

GRADE=int(input(" enter a student's grade (0 : 100) : "))
if GRADE < 0 or GRADE >100:
    print("Invalid Grade!")
elif GRADE >= 90  and GRADE <= 100:
    print(f"Your Grade : A")
elif GRADE >= 80:
    print(f"Your Grade : B")
elif GRADE >= 70:
    print(f"Your Grade : C")
elif GRADE >= 60:
    print(f"Your Grade : D")
else:
    print(f"Your Grade :F") 


print("---------Task 2: Number Checker--------")
number=int(input("Enter a number: "))
if number == 0:
    print("this number is Zero")
elif number < 0:
    print("this number is negative")
else:
    print("this number is  positive")

if number == 1:
    print("the number is odd")
elif number % 2==0:
    print("the number is even")
else:
    print("the number is odd")

print("---------Task 3: Maximum of Three Numbers--------")
listNumber = []
num1 = int(input("Enter first number : "))
num2 = int(input("Enter second number : "))
num3 = int(input("Enter third number : "))
listNumber.append(num1)
listNumber.append(num2)
listNumber.append(num3)
listNumber.sort()
if listNumber[0] == listNumber[1] and listNumber[0] == listNumber[2]:
    print("Note the three of numbers are equal : ", end="  ")
    for i in range(len(listNumber)):
        print(listNumber[i], end="  ")
else:
    print(f"The largest number is : {listNumber[2]}")


print("---------Task 4: Discount Calculator--------") 

total_amount = float(input("Enter the total purchase amount : "))
if total_amount >=0 :

    if total_amount >= 500 :
        print(f"Discount: {0.2 * total_amount}")
        print(f"Final Price: {total_amount -
                              0.2 * total_amount}")
    elif total_amount >= 200:
        print(f"Discount: {0.1 * total_amount}")
        print(f"Final Price: {total_amount - 
                              0.1 * total_amount}")
    else:
        print("No discount")
        print(f"Final Price: {total_amount}")
else:
    print("Invalid Amount!.")
