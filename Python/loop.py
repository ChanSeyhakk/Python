count = 1
while count <= 5:
    print(f"Counting: {count}")
    count = count + 1
    
    
while True:
    number = int(input("Enter a number (or -1 to quit): "))
    
    if number == -1:
        print("GoodBye!")
        break
    
    print(f"You entered: {number}")