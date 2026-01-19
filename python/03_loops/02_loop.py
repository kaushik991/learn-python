# sum of Even number

n=int(input("Enter how many numbers you want to input : "))
numbers=[]

#  taking input from for loop as input

for i in range(n):
    num=int(input(f"enter number{i+1}:"))
    numbers.append(num) # adding the number to the list

print("you entered:",numbers)

sum_even=0

for i in numbers:
    if i%2==0:
        sum_even+=i
print("Sum of the even number is :",sum_even)
    