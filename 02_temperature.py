from groq import Groq
from dotenv import load_dotenv
import os
import time

load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))
model=os.getenv("GROQ_MODEL")

role="user"
prompt="Suggest a name for my food company"

sys_message={
    "role":"system",
    "content":"You are a brand manager who suggests name for my company. Name should be in one word. Suggest only one name."
}

message={
    "role":role,
    "content":prompt
}

messages=[sys_message,message]

for i in range(3):
    response=client.chat.completions.create(model=model,messages=messages,temperature=i)
    print(response.choices[0].message.content)
    time.sleep(0.2)