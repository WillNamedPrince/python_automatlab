print("Enter Your Name: ")
a = input()
if a == '':
    raise Exception("You did not enter anything")
else:
    print(f'Your name is {a}')