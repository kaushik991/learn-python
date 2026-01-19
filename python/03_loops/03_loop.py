num=int(input("which number you want to enter: "))

for i in range(1,16):
    if (i==6 or i==8):
        continue
    print(num,"*",i,"=",num*i)