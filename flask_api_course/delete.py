import requests
url ="http://127.0.0.1:5000/students/5"
response = requests.delete(url)
print(response.json())


