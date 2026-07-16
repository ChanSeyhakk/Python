# Ex 1:
def say_my_name(name):
    print(f"My name is {name}")

say_my_name("Sam chanseyhak")  

# Ex 2:
def add(a,b): 
    return a + b
result = add(3,5)
print(result)
# Ex 3:
def check_pass_fail(score):
    if score >= 50:
        return "Pass"
    else:
        return "Fail"
def show_result(score):
    result = check_pass_fail(score)
    print("Score: ", score, "- Result:",result)
    
show_result(92)
show_result(49)    
show_result(50)
    