import json
# Json string to python dictionary   use json.load()


# json string
json_data='{"name":"kaushik","age":22,"city":"Ranchi","sex":"male"}'

# convert json string in python dictionary

python_dict=json.loads(json_data)

print(python_dict)
print(python_dict["age"])
