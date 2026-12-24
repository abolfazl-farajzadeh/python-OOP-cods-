class work :
    def __init__(self, name, lastname, Law):
        self.name = name
        self.lastname = lastname
        self.Law = Law


    def update_law(self):
        self.new_law = self.Law +(self.Law + 0.1)
        return self.new_law

worker = work("lias", "Emily", 35000000)
print(worker.update_law())