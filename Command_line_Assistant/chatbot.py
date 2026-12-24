import os
import requests
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization" : f'bearer {api_key}',
    "Content-type" : "application/json"
}

prompt = input("Ask AI:")

data = {
    "model":"openai/gpt-oss-20b",
    "messages" : [
        {"role" : "system",
        "content":
        "you are a Helpful AI Assistant"\
        "Guide me in a simple manner"},
        {"role":"user","content":prompt}
    ],"temperature":0.5
}


response = requests.post(url,headers=headers,json=data,
                         timeout=60)




print(response.status_code)


if response.status_code == 200:
    result = response.json()
    print("\nAI:",result["choices"][0]["message"]["content"])

else:
    print("Status Code is:",response.status_code)
    print("Error:",response.text)