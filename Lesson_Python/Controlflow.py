#Lesson4: Control Flow(if/elif/else)

score = int(input("Enter your score: "))

if score >= 90:
    print("Grade: A - Excellent")
elif score >= 80:
    print("Grade: B - Good job")    
elif score >= 70: 
    print("Grade: C - Not bad")   
elif score >= 50: 
    print("Grade: D - You passed")
else:
    print("Grade: F - Please try again.")       
    
age = 25
has_ticket = True

if age >= 18 and has_ticket == True:
    print("You can enter the concert.")  
    
if age >= 18 or has_ticket == True:
    print("You might be allowed in.")    

#Summary:
# 1. if / else : runs one or the other
# 2. if / elif / else : check multiple conditions
# 3. Equal to : ==
# 4. Not equal : !=
# 5. Greater / Less : > < >= <=
# 6. Both true : and
# 7. Either true : or 
# 8. Revere: not


# A Real Program - Login System
print("===== Welcome to MyApp =====")

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "1234":
    print("Login successfull ! Welcome back.")
elif username == "admin" and password != "1234":
    print("Wrong password. Try again.")    
else:
    print("Username not found.")    

number = int(input("Enter a number: "))
if number > 0:
    sign = "Positive"
elif number < 0:
    sign = "Negative"  
else:
    sign = "Zero"

if number % 2 == 0:
    parity = "Even"
else:
    parity = "Odd"  
        
print(f"{number} is {sign} and {parity}")        