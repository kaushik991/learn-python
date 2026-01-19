
class car:
    def __init__(self,brand,model):
        self.brand=brand
        self.__model=model
    def full_name(self):
        return f"{self.brand}{self.__model}"
    def setter(self,m):
        self.__model=m
    def getter(self):
        return self.__model
    
    @staticmethod
    def car_discription():
        return "This is an electric car"
    
class Electric_car(car):
    def __init__(self,brand,model,battery_size):
        super().__init__(brand,model)
        self.battery_size=battery_size

my_ecar=Electric_car("Tesla","model-x","90KWH")
print(my_ecar.brand)
# print(my_ecar.model)
print(my_ecar.battery_size)

my_car=car("Tesla","model-x")
# print(my_car.car_discription())
print(car.car_discription())
# print(my_car.brand)
# print(my_car.model)
print(my_car.full_name())
my_car.setter("model-z")
print(my_car.getter())
