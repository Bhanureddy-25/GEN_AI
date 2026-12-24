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

#Crete a function to make the conversation repeated and
#store the response in a text file

def ask_ai(prompt):
    data = {
        "model":"openai/gpt-oss-20b",
                "messages" : [
                    {"role" : "system",
                    "content":"you are a Helpful AI Assistant"\
                    "Guide me in a simple manner"},
                    {"role":"user",
                     "content":prompt}
                     ],"temperature":0.5
    }
    resposne = requests.post(url,headers=headers,json=data,timeout=60)


    result = resposne.json()
    return result["choices"][0]["message"]["content"]

#Interaction start
while True:
    question = input("\n Enter your question \n        or \n type exit to stop: ")
    if question.strip().lower() == "exit":
        print("Goodbye,take care for now")
        break
    try:
        answer = ask_ai(question)
        print("\n AI response:")
        print(answer)
        #store the conversion in .txt file
        with open("Chat_History.txt",'a',encoding='utf8')as file:
            file.write(f'Question:{question}\n')
            file.write(f'Answer:{answer}\n')

        print("\n Response saved successfully in file")
    except requests.exceptions.RequestException as error:
        print("API Error:",error)

        print("=="*50)