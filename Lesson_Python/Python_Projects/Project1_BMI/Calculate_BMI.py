# Project 1:Calculate BMI = Body Mass Index

weight = float(input("Enter your weight(kg): "))
height = float(input("Enter your height(m): "))
bmi = weight / height ** 2
bmi = round(bmi, 2)

if bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal weight"    
elif bmi < 30:
    category = "Overweight"    
else:
    category = "Obese"    
    
print(f"Your BMI is: {bmi}")    
print(f"Category: {category}")