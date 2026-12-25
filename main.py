from dotenv import load_dotenv
from openai import OpenAI
import os
load_dotenv()
api_key=os.getenv("OPENROUTER_API_KEY")
client=OpenAI(api_key=api_key,base_url="https://openrouter.ai/api/v1")


print("Ai assistant started!")
print("Type /exit to stop the conversation")

while True:
    question=input("Ask your programming question: ")
    if question=="/exit":
        print("Goodbye!")
        break
    messages=[
        
        {
            "role": "system",
            "content": "you are a java professor explain concepts in simple french without examples."
        },                
        {
            "role": "user",
            "content": question
        }
    ]
    try:
        response=client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            stream=True
        )

        for chunk in response:
            content=chunk.choices[0].delta.content
            if content is not None:
                print(content,end="",flush=True)

    except Exception as e:
        print("Error:",e)