class Student:

    def __init__(self,*args):
        if len(args) == 0:
            print("No arguments")

        elif len(args) == 1:
            print("One argument:", args[0])

        elif len(args) == 2:
            print("Two arguments:", args)
      


s=Student()            
s1=Student("k")  
s2=Student(12)  
s3=Student("kkk",12)  
s4=Student(s3)




import copy
class Student:

    def __init__(self, obj):
        self.name = obj.name
        self.age = obj.age


class Data:

    def __init__(self, name, age):
        self.name = name
        self.age = age


s1 = Data("John", 22)

s2 = Student(s1)
s3=copy.copy(s1)

print(s2.name)
print(s2.age)













