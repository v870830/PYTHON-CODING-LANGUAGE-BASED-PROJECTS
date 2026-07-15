# number1=20.50
# number2=38.25
# print(number1*number2)

# string1="Amazon"
# string2="River"
# print(string1+"" +string2)



# number1=float(input("enter number1 "))
# number2=float(input("enter number 2"))
# print("multiplication of two number is=",number1*number2)

# message="welcome to python"
# print(message)
# number= int(input("enter a number"))
# number+=5
# print("final output is=",number)


# if 100<10:
#     print("small value:",10)
# else:
#     print("large value:",100)

# age= int(input("enter you age"))
# if (age>=18):
#     print("congratulation you are able to give vote")
# else:
#     print("sorry, you are not able to give vote")

# def print_list(lst):
#     for x in lst:
#         print(x)
# lst=[6,8,9,7,6,5]
# print_list(lst)


# def average_list(lst):
#     sum=0
#     for x in lst:
#         sum+=x
#         average=sum/5
#     print("average of five numbers is=",average)
# lst=[1,2,3,4,5]
# average_list(lst)


# def split_list(lst,n):
#     print("list1=",lst[0:n])
#     print("list2=",lst[n:len(lst)])
# lst=[1,2,3,4,5]
# split_list(lst,2)


# def pass_list(lst):
#     print("list befor reversing=",lst)
#     lst.reverse()
#     return lst
# lst=[98,78,67,56,45]
# pass_list(lst)


# def five_multipler(k):
#     lst=[]
#     x=1
#     while x<=5:
#         mul=k*x
#         x+=1
#         lst.append(mul)
#     print(lst)
# five_multipler(5)


# def even (a,b):
#     list=[]
#     for x in range (a,b):
#         y= list.append(x)
#         if (a%2==0):
#             print(y)
#     return list
# print(even(2,10))





# def is_lst_palindrome(lst):
#     if (lst[0:len(lst)==lst[len(lst):0]]):
#         print("true ,list is an palindrome ")
#     else:
#         print("sorry your list is not palindrome")
# lst=[1,2,3,2,1]
# print(is_lst_palindrome(lst))



# def check_duplicate(lst):
#     lst2=[]
#     for i in lst:
#         if (i not in lst2):
#             lst2.append(i)
#         else:
#             return True
#     return False

# lst=[2,4,5,6,7,4,3]
# print(check_duplicate(lst))

# list=[]
# for i in range (0,5):
#     x= int(input ("enter the element in list"))
#     list.append(x)
# print(list)
# def maximumlist(list):
#     my_max=list[0]
#     for i in list:
#         if (my_max<i):
#             my_max=i
#     return my_max
# y=maximumlist(list)
# print(y)

# a=345
# print(type(a))
# a=34.56
# print(type(a))
# a="India"
# print(type(a))
# a=[345,34.56,"India"]
# print(type(a))


# a=345.65
# print(type (a))

# a=45+5j
# print(type (a))


# a='''hello 
# i am python  widely used, such as web development, data  ")


# def grade_list(mark):
#     if ( mark>=90):
#         print("congratuilion your grade is = A")
#     elif (mark <90 and mark>=80):
#         print("your grade is = B")
#     elif (mark>=60 and mark <80):
#         print("your grade is = C")
#     else:
#         print("your grade is = D")
# grade_list(99)
# grade_list(9)
# grade_list(87)
# grade_list(65)
# grade_list(56)
# grade_list(42)




# def duplicate(lst):
#     lst2=[]
#     for x in lst:
#         if (x not in lst2):
#             lst2.append(x)
#         else:
#             return True
#     return False
# lst=[3,5,7,8,98,78,98]
# print(duplicate(lst))


# def reverse_list(lst):
#     print("lst before reverse=",lst)
#     lst2=[]
#     count=1
#     for x in range (0,len(lst)):
#         lst.append(lst[len(lst)-count])
#         count+=1
#     lst2=str(lst2)
#     lst2="".join(lst2)
#     return lst2
# lst=[89,98,76,90,99]
# print(reverse_list(lst))



# l1=[1,2,3]
# l1=l1+[4,5,6]
# print(l1)


# list1=[[n,n+1,n+2] for n in range (0,3)]
# print(list1)
# l=["a","b","c","d","e","f","g","h","i","j"]
# print(l[0:2])


# string="donald trumph"
# k=[print(i) for i in string if i not in "aeiou"]
# print(k)


# def func1(l):
#     l[0]="a"
# l1=[1,2,3]
# func1(l1)
# print(l1)


# l1=["a","b",3,4,5]
# l1[::-1]
# print(l1)


# list1=[10,30]
# list2=list1
# list1[0]=40
# print(list2)


# list1=["a","b","c"]
# list2={"b","a","c"}
# if  (list1==list2):
#     print("yes")
# else:
#     print("no")


# # searching and sorting in a list
# def find_element(list,key):
#     for i in range(0,len(list)):
#         if (list[i]==key):
#             return i
#             break
#     return -1
# list=[66,77,88,99,100]
# x=find_element(list)
# print(x,88)
    
# def student():
#     print("hello ,welcome student please sit")
# s1=student()
# print(s1)
# s2=student()
# print(s2)
# s3=student()
# print(s3)
# s4=student()
# print(s4)
# s5=student()
# print(s5)



# class rectangle:
#     length=35
#     breatdh=45
#     area=length*breatdh
# r1=rectangle()
# print("length of rectangle =",r1.length)
# print("breadth of r1=",r1.breatdh)
# print("area of rectangle=",r1.area)



# class family:
#     fathername="Nityanand Aggarwal"
#     mothername="Nisha Aggarwal"
#     name="Vansh Aggarwal"
# f1=family()
# print("name of my father=",f1.fathername)
# print("name of my mother is=",f1.mothername)
# print("name of my =",f1.name)


# class display_message:
#     print("welcome to python program ")
# d1=display_message()
# print(d1)
# d2=display_message()
# print(d2)
# d3=display_message()
# print(d3)


# class calc_area:
#     radius=4
#     area=radius**2
# c1=calc_area()
# print(c1.area)

# tuple set and dictinary



# def create_tup(laws):
#     print(laws)
# laws=(1,2,3,4)
# print(create_tup(laws))

# def add_tup(laws):
#     laws.append(5)
# laws=[1,2,"hello"]
# print(add_tup(laws))

# def sum_all(tuple):
#     sum=0
#     for x in tuple:
#         sum+=x
#     return sum
# tuple=[3,4,2,5,22]
# print(sum_all(tuple))


# def change_list(lst):
#     tuple=()
#     for x in lst:
#         tuple.excend(x)
#     return tuple
# lst=[23,4,565,76,89]
# print(change_list(lst))

# t=[(1,"tuple","changroad"),(2,"lapu","haryana")]
# for no,name,village in t:
#     print(no,name,village)



# l1=["black","white","gray"]
# l2=[255,0,100]
# print(l1[0],l2[0])
# print(l1[1],l2[1])
# print(l1[2],l2[2])


# t=(1,3,2,4,6,5)
# tu=()
# for x in range (0,len(t)):
#     if (x%2==0):
#         tu+=(t[x],)
# print(tu)


# dict={"name":"vansh aggarwal",
#       "roll":23,
#       "candidate id":12520812}
# for key in dict:
#     print(key,":",str(dict[key]))


# dict={"vansh":99,"sahil":99,"priyanshu":100}
# for x in dict.keys():
#     print(x,dict.get(x,0))


# # def square_number(n):
# #     d=dict()
# #     for i in range (1,n+1):
# #         if i not in d:
# #             d[i]=i*i
# #     return d
# # x=square_number(5)
# # print(x)

# def find_number(l):
#     d={}
#     d["sump"]=0
#     d["sumn"]=0
#     for i in l:
#         if (i>0):
#             d["sump"]+=1
#         elif (i<0):
#             d["sumn"]+=1
#     print(d)
# l=[1,2,-3,-4,-5]
# print(find_number(l))


# def eval_program(x):
#     y=-2+x**2+3*(x**3)
#     print(y)
# print(eval_program(2))


# def main():
#     average_rainfall={}
#     average_rainfall["mumbai"]=765
#     average_rainfall['chenai']=850
#     print(average_rainfall)
# main()

# init_tuple=()
# print(init_tuple._len_())

# t=(1,2,3,4)
# t[2]=10
# print(t)

# a=((1,2),)*7
# print(len(a[3:6]))


# my_dict={}
# my_dict[(1,2,3)]=12
# my_dict[4,5]=2
# print(my_dict)

# jeresy={"sachin":10,"virat":18}
# jeresy[10]

# capital={"India":"Delhi","srilanka":"colombo"}
# capital=list(capital.values)
# print(capital)
# d={("india"):1,("usa"):2}
# print(d)




# s1={1,2,3,4}
# s2={(1,2),(23,45)}
# # s3={[1,2],[23,45]}
# print(s1)
# print(s2)
# # print(s3)

# fruits=("banana","grapes","mango","watermelon")
# print(max(fruits))
# print(min(fruits))



# list1=[1,2,"one","hi"]
# print(list1)
# print(list1[-1:-3])

# l=[1,4,6,22,44,12,56,66,["a",87,90.8],[98,76]]
# # print(l[1:4])
# # print(l[3:-3])
# # print(l[0:4])
# # print(list1+l)
# # print(2*list1+l*2)
# print(l[-1][-1])



# value1=input("enter the first value:")
# value2=input("enter the second  value:")
# value3=input("enter the third value:")
# list1=[value1,value2,value3]
# print("list1=",list1)
# value4=input("enter the 4th value:")
# value5=input("enter the 5th value:")
# value6=input("enter the 6th value:")
# list2=[value4,value5,value6]
# print("list2",list2)
# print("adding of list=",list1+list2)
# y=list1+list2
# print(y[-4])


# print(myset1)
# print(type(myset1))

# list=[1,2,3,3,4,4]
# myset1={1,2,3}
# myset= set(list)
# print(myset)
# print(type(myset))


# myset={1,2,3,"hello"}
# list1=myset()
# print(list1)


# mytuple=(1,)
# print(mytuple)
# print(type(mytuple))



# list=[1,2,22,2,3]
# list2=[]
# for i in list:
#     if (i not in list2):
#         list2.append (i)
#         print(list2)
#     else:
#         print("false")

# str1="this is a python \n this is a bicycle "
# print(str1)

# str=('hello python \ni am vansh')
# print(str)
# list=[7,98,87,"hello"]
# list.reverse()
# print(list)


# list=[1,2,3,4,2]
# print(list)
# tup=(3,4,5,3,4)
# # print(tup)
# dict1={}
# dict={"key":"value pair",
#       "name":"vansh",
#       "name":"vansh",
#       "subjects":{
#           "math":98,
#           "science":78,
#           "physics":7
#       }}
# # print(dict["name"])
# print(dict)

# dict["name"]="rahul yadav"
# print(dict)
# print(dict.keys())
# print(dict.values())
# print(dict.items())


# print(dict)
# print(dict.items())
# print(dict.values())
# print(dict.keys)

# dict["subjects"]="hello my dear parents"
# print(dict)

# print(dict.get("key"))
# dict.update({"name":"vansh aggarwal"})
# print(dict)
# # dict.update({"village":"changroad"})
# # print(dict)

# new_dict={"name":"rahul bhardwaj"}
# dict.update(new_dict)
# print(dict)

# list is mutable , tuple is immutable ,dictionary is imutable, set is also mutable,set elements are immutable,
# list allow duplicate value ,tuple also allow duplicate value ,set do not allow duplicate value ,dictionary also do not allow duplicate values ,


# set------>
# # myset=set()
# # print(type(myset))
# set={1,2,3,4,5}
# print(type(set))
# list=[1,22,3,2,4,3,4,5]
# list.remove(22)
# print(list)
# list.pop(4)
# print(li
# print(set.add("vansh aggarwal"))
# print(set)
# print(set.remove(8))
# print(set)


# collection={"hello","world","how are you"}
# # print(collection.pop())
# # print(collection.pop())
# vansh={"no","yes"}
# # ram=collection+vansh
# # print(ram)
# # print(collection.union(vansh))



# print("helo how are you aap kaise ho ")
# print("yha i amfine tell me about yourself ")
# print("hello my nam is bvansh aggarwak")



# print("hgello my dear friebd how are youy please tell me about yuorself ")
# # print("my name is vansh aggarwal my name is vansh aggarwal you know about yourself ")
# # print("i want to ask you abot yiourself that hoe are you what sis ypu name my name is vansh aggarwal yha yha rly ")
# # print("life is hell but stuill you feel poroud yours elf my name is bamvsk  cjg dr tnhju es ji kuv mu yr  wd gfyc vvfbdhfk mu d h fryrnjvhncf h   djhm blb g d gyfhbgdb k8mkoimaol mu yname is bamsj aggarwakl then wyh ")



# l=[1,2,2,2,3,3,"hello"]
# myset=set(l)
# print(myset)

# set={2,3,4,44}
# l=list(set)
# print(l)

# print(hex(45))
# print(oct(45))

# n=int(input("n: "))
# print((n*(n+1))/2)
# print(n*(n+1))
# a=5
# v=a*6
# print(f"{v:.4f}")


# a=int(input("num1: "))
# b=int(input("num2: "))
# a1=a//10
# a2=a%10
# b1=b//10
# b2=b%10
# l1=a1**2
# l2=a2**2
# l3=b1**2
# l4=b2**2
# sqa=l1*l2
# sqb=l3*l4
# l=sqa-sqb
# if(l>0):
#     print("P")
# elif(l<0):
#     print("N")
# else:
#     print("Z")



# set={1,2,3,4,"helllo"}
# mydict=dict(set)
# print(type(mydict))



# class car():
#     def __init__(self, name, colour):
#         self.name = name
#         self.model =colour
#     def get_speed(self):
#         print("top speed of"+self.name+"is 150 km/hr")

# Honda_city=car("Honda city", "red")
# Honda_city.get_speed()    



def count_vowel(input_strin)