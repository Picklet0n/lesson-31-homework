class BMW:

    def __init__(self,model):
        self.model = model

    def display(self):
        print(self.model)

class Ferrari:

    def __init__(self,model):
        self.model = model

    def display(self):
        print(self.model)

car = BMW("Z4")
car2 = Ferrari("Berlineta")

car.display()
car2.display()