# age=27
# print("i am " +str(age)+"years old ")
# print("i am {}years old".format(age))
# print("i am %d years old "%age)

# %d for integer 
# %s for string 
# %f for float 
# all three are updated method 


# print(f"i am {27} years old") new method 


# my_name="tushar"
# age=27
# print("my name is{} and age is {}.".format(my_name,age))


# print(23//2)
# print(12//3)
# in float we will get float print(3.0//4.0)

# num1=int(input())
# num2=int(input())
# sum=num1+num2
# print("{}+{}={}".format(num1,num2,sum))


# we will do this means add a block on left dide and replace value in next block and the last block come the same value of last block 
# its means not come in that block which we add no


# both are on left side ex 10.3.1on codetantra
# x<<1 means we shifted the value in one breat 
# x<<2 means we will shifted the value in 2 bits 
# in left value increase twice of first


# in right side the value will divide 2 times on right side

# x=4
# y=4
# print(id(x)) #used to find id
# print(id(y))



num=int(input())
sum=0
if(num==0):
    sum=1
else:
    if(num<0):
        num-=num
    while num>0:
        num//10
        sum+=1
print(sum)
  