x= int (input ("enter a three digit number"))
sum=0
num=x
while num>0:
   rem= x%10
   cube=rem**3
   sum+=cube
   num//10
if (sum==x):
   print("congratulation ,your enterd number is an armstrong number")
else:
   print("sorry , your intered number is not  an armstrong number")

   


