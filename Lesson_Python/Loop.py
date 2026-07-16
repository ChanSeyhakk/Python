# Lesson 5: Loops
# what is Loop?
# Loop repeats the same action over and over until the job is done , then stops.

#Example:
for i in range(100):
    print("Good morning")
    
# There are two types of Loops:
# for loop = You know many times to repeat.
# while loop = You repeat until something changes.

for i in range(5):
    print(i) 
    #Output = 0 1 2 3 4
    
# for = keyword that starts the loop
# i = counter variablew (like a step counter)   
# in = keyword meaning "go through each" 
# range = count from 0 up to (but not including) 5
# : = colon required!
        
# 1.Understanding range()        
range(5) # 0,1,2,3,4
range(1,6) # 1,2,3,4,5 (start at 1, stop before 6)
range(0,10,2) # 0,2,4,6,8 (start , stop , step)
range(10,0,-1) # 10,9,8,7,6,5,4,3,2,1 (counting backwards!)

#Example:
#Count from 1 to 5
for i in range(1,6):
    print(i)
# 1,2,3,4,5

#Count even numbers
for i in range(0,11,2):
    print(i)
# 0,2,4,6,8,10

for i in range(5,0,-1):
    print(i)
print("Blast off")    
# 5,4,3,2,1, Blast off! 