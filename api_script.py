import requests
import json

url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    with open("response.json", "w") as file:
        json.dump(data, file, indent=4)

    print("API Data Fetched Successfully!")
else:
    print("Error:", response.status_code)
    
