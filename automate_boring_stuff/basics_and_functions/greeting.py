print("Helloo, friend")
a = input("What is your name?   ")
print(f"Nice to meet you, {a}, I am Python")

"""while True:
    try:
        b = int(input("How old are you?   "))
        break
    except:
        print("Enter your age in digits!")

print(f"You were either born in {2026-b} or late {2025-b}")"""


loop = 1
do = "Enter your age in digits!"
try:
    b = int(input("How old are you?   "))
    print(f"You were either born in {2026-b} or late {2025-b}")
    
except:
    while loop <=5:
        try:
            b= int(input(do + "!"*(loop-1)))
            print(f"You were either born in {2026-b} or late {2025-b}")
            break
        except:
            if loop == 5:
                print("English, motherlover, do you speak it??")
                break
            else:
                loop +=1
                continue
        
