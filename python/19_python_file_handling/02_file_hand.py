# Writing a file

file = open(r"E:\programming\python\19_python_file_handling\example.txt", "w")
file.write("Hello, i am writting a file ")
file.write("\ni am writting again")


file = open(r"E:\programming\python\19_python_file_handling\example.txt", "a")
file.write("\nThis line is added later.")
file.close()