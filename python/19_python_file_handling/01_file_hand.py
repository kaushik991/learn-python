#   reading a file 

file = open(r"E:\programming\python\19_python_file_handling\example.txt", "r")

# read entire file
content = file.read()

print(content)

#read line by line
line1=file.readline()
lines=file.readlines()

print(line1)
print(lines)

file.close()
