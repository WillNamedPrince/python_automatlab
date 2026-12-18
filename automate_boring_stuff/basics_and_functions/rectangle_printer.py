


print("Rectangle Printer" + "\nEnter 'stop' to quit")
while True:
    reply = input('\n\nEnter width for rectangle:   ')
    if reply.lower()== 'stop' :
        break
    else:
        try:
            width = int(reply)
            print('\n')
        except:
            print("Enter integers!")
            continue
        
        for i in range(5):
            print('0' * width)

    
