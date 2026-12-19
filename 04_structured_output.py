from groq import Groq
from dotenv import load_dotenv
import os
from pydantic import BaseModel

load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))
model=os.getenv("GROQ_MODEL")

class Ticket(BaseModel):
    name:str
    email:str
    issue:str

schema=Ticket.model_json_schema()

response_format={"type":"json_object"}

system_prompt=f"""
    Extract the personal information from the ticket strictly based on this schema and give a json output.
    {schema}
    """

message_system={
    "role": "system",
    "content": system_prompt
}

text="Hello My name is Zagesh. Yesterday I broke up with my girlfriend, I have an iphone which is not working at all. My address is delhi. My email is abc@gmail.com. My contact number is 82134"
prompt=f"""
    This is a customer ticket. Please extract the personal information from this.
    {text}
    """

message={
    "role":"user",
    "content":prompt
}

messages=[message_system,message]

response=client.chat.completions.create(model=model, messages=messages, response_format=response_format)

answer=response.choices[0].message.content
print(answer)


#How to read this
import json
raw_json=answer
data_file=json.loads(raw_json)
ticket=Ticket(**data_file)

print(ticket.name)
print(ticket.email)
print(ticket.issue)