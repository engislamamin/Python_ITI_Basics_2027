    # a. Store members so a name can be found from the card number
members = {
        101: "Hana",
        102: "Karim",
        103: "Salma",
        104: "Omar",
    }

unique_visitors = set()
total_scans = 0

print("Welcome to Pulse Gym Check-In Desk!")

# b. Repeatedly ask for a card number; 0 closes the desk
card = int(input("Enter card number (0 to close): "))
while card != 0:
    found = False

    # c. Go through the members one by one
    for member_card, name in members.items():
        if card == member_card:
            print(f"Welcome, {name}!")
            # d. Count each member only once as a visitor
            unique_visitors.add(member_card)
            # f. (Bonus) Count every scan of a member's card
            total_scans += 1
            found = True
            break

    if not found:
        print("Card not recognized")

    card = int(input("Enter card number (0 to close): "))

    # e-f. Display summary when the desk closes
print("\nDesk closed.")
print("Number of different visitors:", len(unique_visitors))
print("Total member card scans:", total_scans)