import csv
data = [{'Name': 'kaushik', 'Age': 22, 'City': 'Delhi'},
       {'Name': 'Bob', 'Age': 23, 'City': 'Ranchi'}]

fieldnames = ['Name', 'Age', 'City']

with open("people.csv", "w", newline='') as file:
    writer = csv.DictWriter(file,fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(data)