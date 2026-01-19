import requests

'''url="https://jsonplaceholder.typicode.com/posts"

data={
    "Title":"This is my first fucking post",
    "Body":" i dont have consistency i only talk big but do nothing!"
}
response=requests.post(url,json=data)

if response.status_code == 201:
    print("post created successfully:",response.json())
else:
    print("Error:",response.status_code)'''

url="https://jsonplaceholder.typicode.com/todos"

data={
    "ID":1,
    "Title":"Man with unrequired love",
    "Page":456
}
response=requests.post(url,json=data)
if response.status_code == 201:
    print("post created successfully:",response.json())
else:
    print("Error:",response.status_code)