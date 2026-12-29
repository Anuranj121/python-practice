n=int(input("enter a number"))
count=0
for i in range(n):
    num=int(input("enter a number"))
    if num>n:
        print("it is high")
        count=count+1
    elif num==n:
        print("you are correct the number is",n,"you have tried",count,"times")
        break
    else:
        print("it is low")
        count=count+1
