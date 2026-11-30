#factorial of the number
fact =1
n=int(input("enter the n value"))
for i in range(1,n+1):
    fact=fact*i
    print("the factorial:",n,"is",fact)