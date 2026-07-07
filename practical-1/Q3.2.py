rows=(int(input("enter the number of rows=")))
k=0

for i in range(1,rows+1):
    for space in range(1,rows-i+1):
        print(" ",end="")
    for k in range(1,2*i):
        print("*",end="")
    print()
