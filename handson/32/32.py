class employee:
    def __init__(self,name,department,salary):
        self.name=name
        self.department=department
        self.salary=salary

emp1=employee("parth","it",120000000000000)
emp2=employee("xyz","mech",120000000000000)
emp3=employee("sss","civil",120000000000000)


print(emp1.name,emp1.department,emp1.salary)
print(emp2.name,emp2.department,emp2.salary)
print(emp3.name,emp3.department,emp3.salary)