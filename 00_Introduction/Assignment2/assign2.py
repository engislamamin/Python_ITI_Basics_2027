#Task 1: Positive Numbers Collector
print("=================Task1==========================")
numbers = []
while True:
    value = int(input("Enter a number (0 to stop): "))
    if value == 0:
        break
    if value < 0:
        continue
    numbers.append(value)

print("Numbers:", numbers)
print("Count:", len(numbers))
print("Sum:", sum(numbers))

#Task 2: Exam Scores Analyzer
print("=================Task2==========================")
scores = (75, 90, 60, 85, 90)
print("Scores:", *scores)
print("Highest score:", max(scores))
print("Lowest score:", min(scores))
print("Count of 90:", scores.count(90))

target = int(input("Enter a score to search: "))
found = False
for score in scores:
    if score == target:
        found = True
        break
if found:
    print("Score found!")
else:
    print("Score not found!")

#Task 3: Unique Hobbies & Common Interests
print("=================Task3==========================")
hobbies = set()

for i in range(1, 6):
    hobby = input(f"Enter hobby {i}: ").strip().lower()
    hobbies.add(hobby)


print("Your unique hobbies:", hobbies)
print("Total unique hobbies:", len(hobbies))

friend_hobbies = {"reading", "coding", "swimming"}

print("Common hobbies:", hobbies & friend_hobbies)
print("All hobbies:", hobbies | friend_hobbies)

#Task 4: Student Grades Directory
print("=================Task4==========================")
students = {"Ali": 85, "Sara": 92, "Omar": 78}
name = input("Enter new student name: ")
grade = int(input(f"Enter {name}'s grade: "))
students[name] = grade
print("All Students:")
for student, score in students.items():
    print(f"{student}: {score}")

search = input("Search for a student: ")
if search in students:
    print(f"{search}'s grade: {students[search]}")
else:
    print("Student not found!")