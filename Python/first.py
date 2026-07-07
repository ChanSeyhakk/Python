age = int(input("How old are you ?"))
birth_date = 2026 - age
print(f"You were born in {birth_date}")


if age < 19:
    print("You are a teenager.")
elif age < 60:
    print("You are an adult.")
else:
    print("You are a senior citizen.")  
    
          