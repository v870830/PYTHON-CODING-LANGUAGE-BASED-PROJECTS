# data=open("demofile.txt","r")
# content=data.readlines()
# line_no=int(input("which line you want to avoid"))
# list1=[]
# for i in range(len(content)):   
#     if line_no!=i:
#         p=content[i].split()
#         for x in range(len(p)):
#             list1.append(p[x])
# y=list1
# print(list1) 
# print(y[6])
       
# ['hello', 'i', 'am', 'vansh', 'aggarwal', 'and', 'i', 'am', 'from', 'harayan', 'do', 'you', 'know', 'me']

# to change the content 
# with open("demofile.txt","r") as f:
#     # line=f.readline()
#     for line in f:
#         while len(line)!=0:
#             print(line[:4]+"#"+line[5:])
#             line=f.readline()

# file1=open("demofile.txt","r")
# data1=file1.readlines()
# # p

# with open ("demofile.txt","w") as f:
#     f.write("\n hello i am new adding line can youu add me dam dam dubba dubba")
# with open("demofile.txt")as f:
#     print(f.read())


# count=0
# with open("demofile.txt","r") as f:
#     for line in f:
#         count+=1
#         if count>=2:
#             print(line.split())
#             print(f"hello i am {count} line of the file")
# print(count)



# with open("demofile.txt","r") as f:
#     for line in f:
#         print(line.strip())


# list1=[]
# with open ("demofile.txt","r") as f:
#     for line in f:
#         y=line.split()
#         list1.append(y)
# p=list1[0]
# z=list1[1]
# fin=dict(zip(p,z))
# print(fin)
# print(list1)


# count=0
# with open ("demofile.txt","r") as f:
#     for line in f:
#         y=line.split()
#         z=len(y)
#         count+=z
#         print(f"the length of word in first line is {z}")
# print(count) 

# count=0
# with open ("demofile.txt","r") as f:
#     for line in f:
#         # y=line.split()
#         z=len(line)
#         print(f"hello the charvhjj {z}")
#         count+=z
# print(count) 


# with open("demofile.txt","r") as f:
#     for line in f:
#             p=str(line)
#             print(line[:2]+"#"+line[3:])
#             print(p)




# with open("demofile.txt","r") as f:
#     content=f.readlines()
#     line_no=int(input("which line you want to avoid"))
#     list1=[]
#     for i in range(len(content)):   
#         if line_no!=i:
#             p=content[i].split()
#             for x in range(len(p)):
#                 list1.append(p[x])
#     y=list1
#     print(list1) 
#     print(y[6])                            



# with open("demofile.txt","r") as f:
#     lineskip=int(input("enter which line you want to skip: "))
#     content=f.readlines()
#     list1=[]
#     for i in range (len(content)):  
#         if lineskip!=i:
#             p=content[i]
#             print(p)
#             # for x in range(len(p)):
#             #     list1.append(p[x])
# # y=list1 
# # print(list1)


# with open("demofile.txt","r") as f:
#     content=f.read()
#     list1=content.split()
#     set1=set(list1)
#     dict1={}
#     for el in set1:
#         m=list1.count(el)
#         dict1[m]=el
#     l=sorted(dict1)
#     l.reverse()
#     for k in l:
#         p=dict1.get(k)
#         print(p,k)


print("hello i am vansh aggarwal")