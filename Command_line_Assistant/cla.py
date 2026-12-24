import os
from dotenv import load_dotenv

load_dotenv()


"""

#retrive the token by its name



token = os.getenv("GROQ_API_KEY")


if token:
    print("Token is loaded susccessfully",token[:3])


else:
    print("No Token is found, check the dotenv file")
"""

import groq
import requests
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY is not configured")

url = "https://api.groq.com/openai/v1/models"

headers = {
    "Authorization" : f'bearer {api_key}',
    "Content-type" : "application/json"
}

response = requests.get(url,headers=headers,timeout=30)
print("Status Code:",response.status_code)
print(response.json())

