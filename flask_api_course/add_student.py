import requests

url = "http://127.0.0.1:5000/students"
data = {
    "id": 6,
    "name": "Ravi",
    "age": 22
}
response = requests.post(url, json=data)
print(response.json())

