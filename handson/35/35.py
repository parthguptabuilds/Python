class Member:
    def __init__(self,name,id):
        self.name=name
        self.id=id

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"id: {self.id}")

class student(Member):
    def __init__(self,name,id,course):
        super().__init__(name,id)
        self.course=course
    def display_info(self):
        super().display_info()
        print(f"Course: {self.course}")
class teacher(Member):
    def __init__(self,name,id,subject):
        super().__init(name,id)
        self.subject=subject
    def display_info(self):
        super().display_info()
        print(f"Subject: {self.subject}")

stu= student("Parth",222,"web")
stu.display_info()
print("--------")
tea=student("Dr.dfgh",44,"python")
tea.display_info()