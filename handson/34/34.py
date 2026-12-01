class Student:
    def __init__(self, name, age, marks):
        self.__name = name
        self.__age = age
        self.__marks = marks


    def get_name(self):
        return self.__name

    def set_name(self, new_name):
        self.__name = new_name

   
    def get_age(self):
        return self.__age

    def set_age(self, new_age):
        if 0 < new_age < 120:
            self.__age = new_age
        else:
            print("Age must be between 0 and 120")
            
    def get_marks(self):
        return self.__marks

    def set_marks(self, new_marks):
        if 0 <= new_marks <= 100:
            self.__marks = new_marks
        else:
            print("Marks must be between 0 and 100")


stu = Student("Parth", 18, 85)
print("Name:", stu.get_name())
stu.set_name("Parth Gupta")
print("Updated Name:", stu.get_name())

print("Age:", stu.get_age())
stu.set_age(19)
print("Updated Age:", stu.get_age())

print("Marks:", stu.get_marks())
stu.set_marks(92)
print("Updated Marks:", stu.get_marks())

print("\n--- Testing Invalid Values ---")

stu.set_age(150)     
stu.set_marks(-10)   
