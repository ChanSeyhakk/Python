count = 1 # start from

while count <= 100: # condition
    print(count)
    count = count * 2 # doubling 1 ,2 ,4 ,6,8....
    
    
# Use for - when you know how many times to repeat
for i in range(10):
    print(i) 
    
# Use while - when you don't know how many times, just a condition
password = ""
while password != "1234":
    password = input("Enter password: ")
print("Access granted!")          
    