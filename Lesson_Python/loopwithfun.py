def greet(name):
    print("Hello",name)
    
names = ["Dara", "Sokha","Chanseyhak"]    

for name in names:
    greet(name)
  
def check_pass_fail(score):
    if score >= 50:
        return "Pass"  
    else:
        return "Fail"
    
scores = [92 ,45,78,33,60]

for score in scores:
    result = check_pass_fail(score)    
    print("Score:", score, "- Result:", result)