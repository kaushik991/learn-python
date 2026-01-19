class laptop:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model

    def full_name(self):
        return f"{self.brand}{self.model}"


my_new_laptop=laptop("dell ","XPS")
print(my_new_laptop.brand)
print(my_new_laptop.model)
print(my_new_laptop.full_name())
