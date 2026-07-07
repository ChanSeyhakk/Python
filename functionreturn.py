def add(a,b):
    return a + b
result = add(3,5)
print(result)


def with_print(a, b):
    print(a + b)      # shows on screen but you can't use the result later

def with_return(a, b):
    return a + b      # gives the result back so you can store and use it

total = with_return(10, 20)
print(total + 5)      # 35 — you can use it!