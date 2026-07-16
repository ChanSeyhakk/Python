# Project 2: Temperature Converter

temperature = int(input("Enter temperature value: "))
unit = input("Is it Celsius or Fahrenheit? (C/F): ")

if unit == "C":
    result = (temperature * 9/5) + 32
    converted_unit = "F"
else:
    result = (temperature - 32) * 5/9
    converted_unit = "C"    

result = round(result,)

if unit == "C":
    celsius_temp = temperature
else:
    celsius_temp = (temperature - 32) * 5/9
    
if celsius_temp < 0:
    category = "Frezzing"        
elif celsius_temp < 20:
    category = "Cold"   
elif celsius_temp <= 30:
    category = "Warm"  
else:
    category = "Hot"      

print(f"{temperature} {unit} = {result} {converted_unit}") 
print(f"That's {category}")   