# Lesson 2: Variable
# Variable is container used to store data and it has their own type.
# 4 Basic Type: 
# - Str(string) = Text anyting in quotes.
# - int(integer) = Whole numbers.
# - float = Decimal numbers.
# - bool(boolean) : True / False = Only two values yes or no.

# 1.4 Basic Type of Variables:
# Example:
name = "Alex"
age = 20
height = 1.75
is_student = True

print(name)         # Alex
print(age)          # 20 
print(height)       # 1.75
print(is_student)   # True

# 2. Printing Variable with Text (f-strings)
# This is one of the most useful things in Python. Instead of joining + ,
# you can use an f-string put f before the quote, then use {} to drop variables
# right into your sentence:
# Example:
name = "Alex"
age = 20

print(f"My name is {name} and I am {age} years old.")

# 3. Getting Input from User
#Example:
name = input("What is your name? ")
age = int(input("How old are you? "))

print(f"Nice to meet you {name}")
print(f"Wow {age} years old - you are doing great learning Python.")

