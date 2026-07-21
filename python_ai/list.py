# # l1=[]
# # l2=list()
# # print(type(l1))
# # l1=[1,2,3,4,5,6,7]
# # #l1[st:stop:step]
# # a = [10, 20, 30, 40, 50, 60]
# # print(a[1:4])
# # print(a[:5])
# # print(a[3:])
# # print(a[1:5:2])
# # print(a[:])
# # print(a[::3])
# # print(a[::-1])
# # print(a[-4:100]) 
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# l1=[1,2,3,[11,12,13,[33,44,55]]]
# print(matrix[-1][-1])
# print(l1[3][3][2])


# import copy 
# a = [10, 20, 30] 
# b=copy.copy(a)
# print(id(a))
# print(id(b)) 
# b.append(40)
# print(a)
# print(b)


# import copy
# a = [
#     [1,2],
#     [3,4]
# ]
# b = copy.copy(a)
# print(id(a))
# print(id(b))
# b.append([1,1,1]) 
# print(a)
# print(b)
# import copy

# employee = [
#     ["Ram",50000],
#     ["Sam",70000]
# ]

# new_employee = copy.copy(employee)

# new_employee[0][1] = 80000

# print(employee)





import copy

a = [
    [1,2],
    [3,4]
]

b = copy.deepcopy(a)
b[0].append(100)
print(b)

print(a)
print(b)


l1=[]
l1.append([12,11])
l1.extend([1,11,112,33])
l1.pop()
l1[0]=99
l1.insert(2,100)
l1[1:3]=[11,22,11]
print(l1)
l1[1:4]=[999]
print(l1)

l2=[1,2,3,4,5,6,7,8]
l2[::2]=[0,0,0,0]
print(l2)
l3=([3]*5)
s1="karthika"
l4=list(s1)
print(l4)

l5=[x*x for x in range(10) if x%2==0]
print(l5)


x1=[1,2,3,6,7,5]
x,*y,z=x1
print(x,y,z)

x1=[1,2,3,4,5,6,7,8,9,10]
res=map(lambda x:x*2,x1)
print(list(res))
print(res)
names = ["alice","bob","john"]

result = map(str.upper, names)
print(list(result)) 
r1=filter(lambda x: x%2==0,x1)
print(list(r1))
