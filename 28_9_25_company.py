class Employee:
    def __init__(self,name):
        self.name = name
    def work(self):
        print(f"{self.name} is working.")

class Manager(Employee):
    def __init__(self,name,team_size):
        super().__init__(name)
        self.team_size = team_size
    def manage(self):
            print(f"Managing a team size of {self.team_size}.")

class SeniorManager(Manager):
    def __init__(self,name,team_size,department):
        super().__init__(name,team_size)
        self.department = department
    def approve_budget(self):
            print(f"Approving budget for {self.department} department.")

employee1 = Employee("Alice")
employee1.work()
manager1 = Manager("Bob", 5)
manager1.work()
senior_manager1 = SeniorManager("Charlie", 10, "Sales")
senior_manager1.work()
senior_manager1.approve_budget()

