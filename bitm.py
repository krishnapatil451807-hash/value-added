n=int(input("enter the number "))
pos=int(input("enter the position "))
bit=int(input("enter the bit "))
if bit==1:
    n=n|(1<<pos)
    print(n)
elif(bit==0):
    n=n & (~(1<<pos))
    print(n)
else:
    print("invalid bit ")