import time

def tick_tock(s):
    for i in range(1,s+1):
        if i % 2 !=0:
            time.sleep(1)
            print("Tick")
        else:
            time.sleep(1)
            print("Tock")

tick_tock(10)
