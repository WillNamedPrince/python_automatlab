def comma(lis):
    index = 0
    sent = ''
    while index != len(lis) -2:
        sent+= str(lis[index]) + ', '
        index +=1
    sent+= str(lis[index]) + ' and ' + str(lis[index+1])
    return sent

print(comma(['me','myself', 'you', 'I',]))

        
    
