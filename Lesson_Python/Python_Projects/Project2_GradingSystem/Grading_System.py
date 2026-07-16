# Project 3: Simple Grading System

name = input("Enter your name: ")
math = float(input("Enter Math score: "))
english = float(input("Enter English score: "))
science = float(input("Enter Science score: "))
total = math + english + science
average = round(total / 3 , 2) # Use round for កំណត់ចំនួនក្បៀសហើយ​ , 2 តំណាងអោយចំនួនខាងក្រោយមាន​ចំនួន​​២ខ្ទង់

if average >= 90:
    comment = "Outstanding!"
    grade = "A"
elif average >= 80:
    comment = "Good Job!"    
    grade = "B"
elif average >= 70:
    comment = "Keep it up!"   
    grade = "C" 
elif average >= 60:
    comment = "Needs improvement"    
    grade = "D"
else:
    comment = "Please see your teacher"    
    grade = "F"
    
print("========== REPORT CARD ===========")
print(f"Student  : {name}")    
print(f"Math     : {math}")
print(f"English  : {english}")
print(f"Science  : {science}")
print("----------------------------------")
print(f"Average  : {average}")
print(f"Grade    : {grade}")
print(f"Comment  : {comment}")
print("==================================")