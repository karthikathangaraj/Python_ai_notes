# from functools import reduce 
# numbers = [10, 20, 30, 40]
# res=reduce(lambda x,y:x if x>y else y,numbers)
# print(res) 

# for ind,val in enumerate("karthika"):
#     print(ind,val) 
# l1=[1,2,3,4,5]
# it=iter(l1)
# print(next(it,"end"))
# print(next(it,"end"))
# print(next(it,"end"))
# print(next(it,"end"))
# print(next(it,"end"))
# print(next(it,"end"))
fruits = ["Apple", "Mango", "Orange", "Apple"]
categories = ["Apple", "Mango", "Orange"]
for fruit in fruits:
    encode=[]
    for category in categories:
        if fruit == category:
            encode.append(1)
        else:
            encode.append(0)
    print(fruit,"->",encode)            


