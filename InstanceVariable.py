class employee:
    companyName = "Apple"
    def __init__(self,name) -> None:
        self.name = name
        self.raise_= 0.02
    def showDetails(self):
        print(f" the name of the employee is {self.name} and the raise  in {self.companyName} is {self.raise_}")

emp1 = employee("Ashish")
emp1.raise_ = 0.3
emp1.companyName = "Google"
emp1.showDetails()
emp2 = employee("Rounak")
emp2.showDetails()