# Get user input
name = input("Enter your name: ")

# Reverse and print the string method 1
for i in range(1, len(name) + 1):
    print(name[-i])


# method 2
name_list = list(name)  
l1 = []

for k in range( len(name_list) ):
    pop_element = name_list.pop()  
    l1.append(pop_element) 

print("List l1 with the popped element:", l1)
print(name_list)

# method 3

name2=""
for j in name:
    name2=j+name2
print(name2)

