class Employee:
    def __init__(self,id,name,dept,salary):
        self.id = id
        self.dept = dept
        self.salary = salary
        self.name = name
    def give_raise(self,perc):
        self.salary * (1 + perc/100)
    def display_info(self):
        print(f"Name is {self.name}: id is {self.id}: salary is {self.salary}: dept is {self.dept}.")
class Manager(Employee):
    def __init__(self, team_size, id, name, dept, salary):
        super().__init__(id, name, dept, salary)
        self.team_size = team_size
    def display_addon(self):
        Employee.display_info(self)
        print(f"The team size is {self.team_size}")
add_now = Manager(201,102, "Bob",10000000000000000,1000)
add_now.give_raise(10)
add_now.display_addon()



