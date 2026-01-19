order_size="medium"

extra_shot=input("Enter whether you want an extra shot (yes/no): ")
extra_shot=bool(extra_shot)

if extra_shot=="yes":
    coffee=order_size+" coffee with an extra shot"
else:
    coffee=order_size+" coffe"
print("order:",coffee)