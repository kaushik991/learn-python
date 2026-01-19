
# a=99

# def sum():
#     a=78
#     print(a)
# sum()
# print(a)


def kk():
    sdk=89
    def infn():
        nonlocal sdk
        sdk*=8
        print("inner fn:",sdk)
    infn()
    print("outer",sdk)
kk()