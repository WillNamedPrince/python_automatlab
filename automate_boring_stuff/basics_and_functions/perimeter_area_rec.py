
try:
    width = float(input("Enter the width of the rectangle:  "))
    length = float(input("Enter the length of the rectangle:   "))
except:
    print("Enter digits only!")
print(f"Area of the rectangle:\n{length*width}")
print(f"Perimeter of the rectangle:\n{2*(length+width)}")
