# list=[1,2,3,4]
# myset1={1,2,3}
# myset= set(list)
# print(myset)
# print(type(myset))
# # convert list into set ask in viva 

# # convert set  into list  ask in viva 
# myset={1,2,3,"hello"}
# mylist=list(myset)
# print(mylist)
# print(type(mylist))


# l=[1,4,6,22,44,12,56,66,["a",87,90.8],[98,76]]
# print(l[-1][-1])

# # zip method is used to make alist to tuples 
# # zip inverse is used to make tuple into list



# # list is mutable , tuple is immutable ,dictionary is imutable, set is also mutable,set elements are immutable,
# # list allow duplicate value ,tuple also allow duplicate value ,set do not allow duplicate value ,dictionary also do not allow duplicate values






# a={1,2,3,4}
# b={3,4,5}
# # print(b-a)

# print(a^b)  #symetric difprint(a&bference also 

# print(a&b)#for intersection

# print(a|b)# for union or all
# print(b-a) #for difference replace and give otput rest elements
# print(a-b)# same as upper

# #task to add element intuple-->
# tup=(1,2,3,"hello")
# mylist=list(tup)
# print(mylist)
# mylist.append ("python")
# print(mylist)

#task to add python  and remove 3
# myset={1,2,3,"hello"}
# myset.add("python")
# print(myset)
# myset.remove(3)
# # print(myset)

# # number=float(input("enter a number which you want to square root="))
# # square=number*1/2
# # print("")

# dict1={"name":"jay","number":157,"age":17}
# print(dict1)
# print(dict["address"])
# print(dict1.get("name"))
# dict1["name"]="vansh aggarwal"
# print(dict1["name"])

# print(dict1["addres"]) #output will come keyerror
# print(dict1.get["address"]) #none so it will better choice than upper


# mydict={"game":"chess","dish":"chicken","place":"home"}


# key1=input("key1:")
# value1=input("value1:")
# key2=input("key2:")
# value2=input("value2:")
# key3=input("key3:")
# value3=input("value3:")
# dict={key1:value1,key2:value2,key3:value3}

# important inecimal form 
# a=5
# v=a*6
# print(f"{v:.4f}")

# eval function 
# print(eval("2+3*4*5*6"))
# a=57
# b=7
# print(eval("2*a+3*b"))

# chr()ouput in ascii and unicode
# print(chr(65))
# # ord function is used on unicode
# age="hello"
# print("hello"+age+"new")

dict={"name":"vansh","age":23}
print(dict.get("name"))
print(dict["name"])