
def collatz(number):
    if number % 2==0:
        return number//2
    else:
        return 3*number+1


print("WELCOME TO COLLATZ SEQUENCE\n\n")

while True:
    entry = input("Enter any integer, or EXIT to quit:  " )
    if entry.lower() == 'exit':
        break
    else:
        try:
            digit = int(entry)
            while collatz(digit) >= 1:
                a = collatz(digit)
                digit =a
                print(a)
                if a == 1:
                    break
                continue
        except:
            print("Enter only integers!")
            continue
