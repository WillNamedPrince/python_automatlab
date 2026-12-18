import os
import re

def search(keyword):
    #regex = re.compile(f'{keyword}',re.IGNORECASE)
    #r = regex.findall
    k = keyword.lower()
    for fN, sub, files in os.walk('C:\\'):
        if k in fN.lower():
            print(fN)
        for s in sub:
            if k in s.lower():
                print(fN + '\\' + s)
        for file in files:
            if k in file.lower():
                print(fN + '\\' + s + '\\' + file)
                            
            
print('\n\n\n', 'SEARCH THE DRIVE'.center(50, "=") + '\n\n')
for i in range(5):
    keyword = input('Enter keyword to find:  ')
    search(keyword)
    print('\n\n')

            
