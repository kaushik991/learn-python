import os

# shows current working directory
print(os.getcwd())

#creating a new folder

# if not os.path.exists("naya_folder"):
#     os.mkdir("naya_folder")
# else:
#     print("folder already existes")

#changeing directory....

os.chdir("DSA")

# cheaking directory again...

print(os.getcwd())

# go back to the parent folder..
os.chdir('..')
print(os.getcwd())

# delete folder
os.rmdir("naya_folder")
print(os.getcwd())