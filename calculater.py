num1=int(input("Enter first number = "))
num2=int(input("Enter second number = "))
op=input("Enter a operator which you want to do = ")
match op:
    case "+":
        print(f"sum of two number{num1} and {num2} = {num1+num2}")
    case "-":
        print(f"subtraction of two number{num1} and {num2} = {num1-num2}")
    case "*":
        print(f"multiplication of two number{num1} and {num2} = {num1*num2}")
    case "/":
        print(f"Division of two number{num1} and {num2} = {num1/num2}")
    case "%":
        print(f"remender of two number{num1} and {num2} = {num1%num2}")
print("I hope you enjoy our mini calculator")

