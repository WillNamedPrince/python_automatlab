
print("welcome to TreePrinter\n", "\nhow many rows will your tree take?\n")
while True:
    try:
        tree_size =int(input("tree size:  "))
        n=1 #tree element multiplier
        a=tree_size #space counter
        for i in range(1,tree_size+1):
            row= (' '*(a-1) + '^'*n)
            print(row)
            n+=2
            a-=1
        leg =(' '*(tree_size-1) + '#')
        for i in range(2):
            print(leg)
            

    except:
        print("only INTEGERS allowed!")
        continue

