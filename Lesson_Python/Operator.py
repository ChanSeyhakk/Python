# Lesson 3: Numbers & Math Operations
# Before we dive in , remember from lesson 2
# int = whole numbers like 5,10,100.
# float = decimal numbers like 3.14 9.99 -0.9.

# Basic Math Operations
# Python uses these symbols for math:
# 1. (+) Addition Ex: 10 + 3 = 13.
# 2. (-) Subtraction Ex: 10 - 3 = 7.
# 3. (*) Multiplication Ex: 10 * 3 = 30.
# 4. (/) Division Ex: 10 / 3 = 3.3333...
# 5. (//)Floor division Ex: 10 / 3 = 3
# 6. (%) Remainder Ex: 10 % 3 = 1
# 7. (**)Power Ex: 10 ** 3 = 1000
# 1.Math Operator
#Example:
print(10+3)
print(10-3)
print(10*3)
print(10/3)
print(10//3)
print(10%3)
print(10**3)

#2. Numbers with Variables
# Example:
apples = 10
oranges = 5
total_fruits = apples + oranges

print(f"I have {total_fruits} fruits in total.")

price_per_item = 25
quantity = 4
total = price_per_item * quantity

print(f"Total cost: ${total}")

#3. Updating a Variable's Value
# Example:
score = 0

score += 10  # Meaning score = 0 + 10
print(score)

score += 5   # Meaning score = 10 + 5
print(score)

score -= 3   # Meaning score = 15 - 3
print(score)

score *= 2   # Meaning score 12 * 2
print(score)

#Challange One
birth_year = int(input("What is your birth year ? : "))
age = 2026 - birth_year
years_until_100 = 100 - age
year_turns_100 = 2026 + years_until_100

print(f"You are {age} years old.")
print(f"You will turn 100 years old in {year_turns_100}")