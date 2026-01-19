
def add_spices(func):
    def wrapper():
        print("Adding little bit spice🌶️:")
        func()
    return wrapper
@add_spices
def get_noodle():
    print("Here is your Noodle🍛:")
get_noodle()