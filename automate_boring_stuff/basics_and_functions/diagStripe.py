'''import time

zero = 0
dot = 50
while dot >=0:
    print(f'{'0' * zero}{'.' * dot}')
    time.sleep(0.1)
    dot -= 1
    zero += 1
         
while zero >=1:
    print(f'{'.' * (dot +1)}{'0' * (zero-1)}')
    time.sleep(0.1)
    dot += 1
    zero -= 1'''


import time

while True:
    for i in range(50):
        print('0' * i + '.' *(50 - i))
        time.sleep(0.01)
    for i in range(50):
        print('.' * i + '0' *(50 - i))
        time.sleep(0.01)

        
