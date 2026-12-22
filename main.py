from dotenv import load_dotenv
from openai import OpenAI
import os
load_dotenv()
api_key=os.getenv("OPENROUTER_API_KEY")
client=OpenAI(api_key=api_key,base_url="https://openrouter.ai/api/v1")

#question=input("Ask your programming question:: ")
messages=[
    {
        "role":"system",
        "content":"You are a friendly python teacher . Explain everything in simple french  with a practical exemples"
    },

    {
        "role":"user",
        "content":"My name is Rania"
    },

    {
        "role":"assistant",
        "content":"Nice to meet you, Rania!"
    },
    
    {
        "role":"user",
        "content":"what is my name?"
    }
    
]
res=client.chat.completions.create(
    model="openrouter/free",
    messages=messages
)

#print("\n AI Answer:")
print(res.choices[0].message.content)