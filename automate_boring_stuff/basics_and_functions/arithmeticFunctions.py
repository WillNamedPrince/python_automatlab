def plus_one(number):
    return number + 1

def add(number1,number2):
    
    for i in range(number2):
        total = plus_one(number1)
        number1 =total
        
    return total
def multiply(number1,number2):
    start = number1
    for i in range(number2-1):
        prod = add(start,number1)
        start =prod
    return prod


a = multiply(25,3009)
print(a)
