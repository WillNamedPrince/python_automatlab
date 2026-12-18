import random
print("Welcome to Xmas Tree Printer\nHow many rows do you require?\n\n")

while True:
    try:
        size = int(input("Tree Size:  "))
        space = size
        branch = 1
        while space>0:
            row_list=''
            for i in range(branch):
                if random.randint(1,4)==1:
                    row_list+='o'
                elif random.randint(1,4)==2:
                    row_list+='*'
                else:
                    row_list+='^'
            row = ' '*(space-1) + row_list
            print(row)
            space -=1
            branch+=2
        stump = ' '*(size-1)+'#'
        for i in range(2):
            print(stump)                
            
            
    except:
        print("enter only integers")
        continue
