# Exercise 1
name = "Sam chanseyhak"
age = 20
city = "Phnom penh"

# Exercise 2
name = "Sam chanseyhak"  # str = text
age = 20                 # int = whole number
gpa = 3.90               # float = decimal number
is_student = True        # bool = True or False

print(f"Name : {name}")
print(f"Age  : {age} years old")
print(f"GPA  : {gpa}")
print(f"Is she / he student {is_student}")

# Exercise 3

age = int(input("Enter your age: "))

if age >= 18:
    print("You can vote")
elif age >= 13:
    print("You are a teenager")    
else:
    print("You are a child")    