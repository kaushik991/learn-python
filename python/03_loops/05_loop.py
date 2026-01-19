# given a string,find the first non-repeated character...

input_str=input("enter the string : ")

for i in input_str:
    if input_str.count(i)==1:
        print("the first non-repeating  char is: ", i)
        break