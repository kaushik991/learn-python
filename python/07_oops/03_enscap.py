
class car:

    tracker=0

    def __init__(self,brand,model):
        self.__brand=brand
        self.model=model
        car.tracker+=1
    def full_name(self):
        return f"{self.__brand}{self.model}"
    def get_brand(self):
        return self.__brand 
    
    @staticmethod
    def car_desription():
        return "A four-wheeled motorized transport vehicle."
    
class Electric_car(car):
    def __init__(self,brand,model,battery_size):
        super().__init__(brand,model)
        self.battery_size=battery_size

my_ecar=Electric_car("Tesla","model-x","90KWH")
print(my_ecar.get_brand())
print(my_ecar.model)
print(my_ecar.battery_size)

my_car=car("Tesla","model-x")
# print(my_car.__brand)
print(my_car.get_brand())
print(my_car.model)
print(my_car.full_name())

his_car=car("BMW","xyz")
print(his_car.get_brand())
print(his_car.model)

print(car.car_desription())


print(car.tracker)



        
