from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))
model=os.getenv("GROQ_MODEL")

role="user"
prompt="Hello"

message={
    "role":role,
    "content":prompt
}

messages=[message]

response=client.chat.completions.create(model=model,messages=messages)
print(response)
print(response.choices[0].message.content)