# # # # def funcname():
# # # #     pass
# # # # def greet(name):
# # # #     print("welcome to python ",name)
# # # # def greet(name,city):
# # # #     print("welcome to python ",name)
# # # # greet("karthika","che")
# # # # def sqrt(x):
# # # #     return x*x 

# # # # print(sqrt(8))


# # # # def cals(a,b):
# # # #     return a+b,a-b,a*b

# # # # print(cals(9,8))




# # # # def add(a,b):
# # # #     print(a)

# # # # add(88,b=89)    

# # # def posi(a1,b1,/,x,y):
# # #     print(a1+b1)

# # # print(posi(1,2,y=9,x=10))    


# # # def keyw(name,*,city):
# # #     print(name,city)

# # # keyw("karthika",city="chen")    


# # # def cals(a1,*a):
# # #     print(sum(a))
# # #     print(a)

# # # cals(1,2,3,4)    

# # # def info(a,**kwargs):
# # #     print(kwargs)

# # # info(1,name="Karthika", age=25, city="Chennai")
# # # info(2,name="Karthika", age=25)



# # # add=lambda x,y:x+y
# # # print(add(8,6))
# # # info=lambda: "karthika"
# # # even=lambda x: x %2 == 0 
# # # print(even(12))

# # # num=[1,2,3,4,5,6,7,8,9,10]
# # # res=list(filter(lambda x: x%2 ==0,num))
# # # print(res)


# # def greet():
# #     print("Hello")

# # print(type(greet)) 

# # def display(fun):
# #     fun()

# # display(greet)    

# # def outer():
# #     def inner():
# #         print("i am in")
# #     return inner
# # x=outer()    
# # x()
# def square(x):
#     return x*x

# def calculate(fun, value):
#     return fun(value)

# print(calculate(square, 5))


# def outer(msg):

#     def inner():
#         print(msg)
    
#     return inner

# hello = outer("karthika")
# bye = outer("Bye")

# hello()
# bye()
# Generators


# def numbers():
#     return list(range(1, 1000001))

# x = numbers()

# def numbers():
#     for i in range(1,100000):
#         yield i

# g=numbers()
# print(next(g))
# print(next(g))
# print(next(g))


def numbers1():
    yield 1*2
    yield 2*3
    yield 4*5

g1=numbers1()
print(next(g1))   
print(next(g1))  
print(next(g1)) 
print(next(g1,"NONe")) 
def count():
    n = 1
    while True:
        yield n
        n += 1

g = count()

print(next(g))
print(next(g))
print(next(g))
print(next(g))
print(next(g))
print(next(g))
print(next(g))
print(next(g))
print(next(g))



