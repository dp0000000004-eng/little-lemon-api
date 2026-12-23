from django.test import TestCase

# Create your tests here.

import requests

headers = {
    "Accept":"application/json",
    "q":"40",
    
}

response = requests.get(
    "http://127.0.0.1:8000/api/menu-items/",
    headers=headers
)

print(response.json())