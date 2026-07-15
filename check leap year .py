x= int (input ("enter your year which you want to find leap year"))
if (x%400==0 and x%100== 0):
    print("congratulation your enterd year is a leap year")
elif (x%4==0 and x%100!=0):
    print("congratulation your interd number is an leap year")
else:
     print( " your interd number is not an leap year")