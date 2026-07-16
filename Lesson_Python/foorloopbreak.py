for i in range(10):
    if i == 5:
        break
    print(i)
    
# break - stop the loop immediately.

for i in range(6):
    if i == 3:
        continue
    print(i)    
    
# continue - skip this round and go to the next.  

# Tips
# Tip 1 - i is just a variable name. You can name it anything:

# for number in range(5):
#     print(number)

# for student in students:
#     print(student)

# Tip 2 — Be careful with while loops. If the condition never becomes False, the loop runs forever and crashes your program:
# Infinite loop — never do this by accident!
# while True:
#     print("running forever...")
    
# Tip 3 — You can use _ when you don't need the loop variable:    
# for _ in range(3):
#     print("Hello!")  # just repeat 3 times, don't need the number