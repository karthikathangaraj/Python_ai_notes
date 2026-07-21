# # name="anitha"
# # for i in name:
# #     print(i)
# # l1=[11,21,13,41,15]
# # for i in l1:
# #     print(i)    
# # for i in range(1,3):
# #     print(l1[i])    
# # fruits = ["Apple", "Orange", "Mango"]
# # for index, value in enumerate(fruits):
# #     print(index, value) 

# # names = ["Alice", "Bob", "Tom"]
# # marks = [80, 90]

# # for n,m in zip(names,marks):
# #     print(n,m)


# # from itertools import zip_longest 
# # for x,y in zip_longest(names,marks,fillvalue="NA"):
# #     print(x,y)


# # l1=[1,2,3,4,5,6]
# # for i in reversed(l1):
# #     print(i)


# # l2=[6,1,7,3,8,4,9,11,90,23,123]
# # for i in sorted(l2,reverse=True):
# #     print(i)


# # for i in range(0,6,2):
# #     print(l2[i])

# # for i in range(10,0,-2) :
# #     print(l2[i])      
# # for i in range(5):
# #     print(i)
# # else:
# #     print("Loop completed")




# # for i in range(5):
# #     if i == 6:
# #         break
# # else:
# #     print("Finished")


# # for i in range(10):
# #     pass

# # s=1
# # e=20
# # for i in range(4):
# #     for j in range(5):
# #         if i>=j:
# #             print(s,end=" ")
# #             s=s+1
# #         else:
# #             print(e,end=" ")
# #             e=e-1
# #     print()            


# # d = {"A": 10, "B": 20} 
# # for k in d:
# #     print(k)

# # for v in d.values():
# #     print(v)    



# # for k,v in d.items():
# #     print(k,v)   


# # l1=(i for i in range(10) if i%2==0)
# # print(next(l1))
# # print(next(l1))
# # print(next(l1))

# # l2=[0,0,0,0,-5]
# # print(any(l2))
# # print(all(l2))

# # from itertools import count
# # for i in count(1):
# #     print(i)
# #     if i==5:
# #         break






# from itertools import cycle,islice
# for x in islice(cycle("ABC"),10):
#     print(x)

# from itertools import cycle

# colors = cycle(["Red", "Green", "Blue"])

# for i in range(7):
#     print(next(colors))







day = 30

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case _:
        print("Invalid")



grade = "A"

match grade:
    case "A" | "B":
        print("Excellent")
    case "C":
        print("Average")
    case "D" | "E":
        print("Pass")
    case _:
        print("Fail")







age = 20

match age:
    case x if x >= 18:
        print("Adult")
    case _:
        print("Minor")



point = (0, 5)

match point:
    case (0, y):
        print("Y-axis", y)
    case (x, 0):
        print("X-axis", x)
    case (0, 0):
        print("Origin")
    case _:
        print("General Point")



