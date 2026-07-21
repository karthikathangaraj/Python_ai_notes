# def decorator(func):
#     def wrapper():
#         print("before the functiom")
#         func()
#         print("after the function")
#     return wrapper    

# # def display():
# #     print("welcome")

# # display=decorator(display)

# # display()

# @decorator
# def display():
#     print("welcome") 

# display()    

import time

def timer(func):

    def wrapper():
        start = time.time()

        func()

        end = time.time()

        print("Time:", end - start)

    return wrapper


@timer
def work():
    for i in range(1000000):
        pass


work()















