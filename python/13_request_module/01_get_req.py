import requests

url="https://api.freeapi.app/api/v1/public/randomjokes?limit=10&query=science&inc=categories%2Cid%2Ccontent&page=1"

response=requests.get(url)

if response.status_code == 200:

    # print(response)
    data=response.json()
    print(data) #print first 5 data..
else:
    print("Error:",response.status_code)
    