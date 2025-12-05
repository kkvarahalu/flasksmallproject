import requests
url="http://127.0.0.1:5000/students/2"
data={'name':'Ganesh Kumar','age':21}
response=requests.put(url,json=data)
print(response.json())
