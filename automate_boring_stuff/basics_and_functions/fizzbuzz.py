
import sys

print("Welcome to FizzBuzz", '\n')

while True:
    reply =input("Enter an integer or 'exit' to quit:   ")
    if reply =='exit':
            sys.exit()

    else:
        try:
            num = int(reply)
        except:
            print("Do you know what an integer is?")
            continue

        if num % 3 ==0 and num % 5 == 0:
            print("FizzBuzz")
        elif num % 3 == 0:
            print("Fizz")
        elif num % 5==0:
            print("Buzz")
        else:
            print(num)
            
        
    
    
