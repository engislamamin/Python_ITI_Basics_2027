
# Welcome message
print("Welcome to Nile Star Cinema!")

# Store prices and discounts
TICKET_PRICE = 90
CHILD_DISCOUNT = 0.50
SENIOR_DISCOUNT = 0.30

# Get customer information
name = input("Enter customer name: ")
age = int(input("Enter customer age: "))
tickets = int(input("Enter number of tickets: "))

# Determine customer category
if age < 12:
    category = "Child"
    discount = CHILD_DISCOUNT

elif age >= 60:
    category = "Senior"
    discount = SENIOR_DISCOUNT

else:
    category = "Regular"
    discount = 0

# Calculate ticket price
#ticket_price = TICKET_PRICE - (TICKET_PRICE * discount)
ticket_price = TICKET_PRICE * (1 - discount)
total = ticket_price * tickets

# Student card bonus
student_card = input("Do you have a student card? (yes/no): ")

if 12 <= age <= 17 and student_card.lower() == "yes":
    total = total * 0.80

# Display receipt
print("\n----- Cinema Receipt -----")
print("Customer:", name)
print("Category:", category)
print("Number of tickets:", tickets)
print("Ticket price after discount:", ticket_price, "EGP")
print("Total price:", total, "EGP")
print("--------------------------")



# Store cinema capacity
HALL_CAPACITY = 120

# Get booking information
booked_seats = int(input("Enter number of already booked seats: "))
wanted_seats = int(input("How many seats do you want? "))

# Calculate available seats
available_seats = HALL_CAPACITY - booked_seats

# Check availability
if wanted_seats <= 0:
    print("Please enter a valid number of seats.")

elif wanted_seats <= available_seats:
    remaining_seats = available_seats - wanted_seats

    print("Booking confirmed!")
    print("Remaining seats:", remaining_seats)

    if remaining_seats == 0:
        print("The hall is now full!")

else:
    print("Booking rejected.")
    print("Only", available_seats, "seats are available.")

