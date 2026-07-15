# factorial program
print("--------factorial-----")
num= int(input ("enter your number"))
fact=1
if (num<0):
    print ("the factorial of interd number is not valid please interd correct number")
if (num==0):
    print("factorial of your interd number is 1")
if (num>0):
    for i in range (1,num+1):
        fact*=i
print("factorial of your number is this",fact)

