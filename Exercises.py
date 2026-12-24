from dotenv import load_dotenv
from openai import OpenAI
import os
load_dotenv()
api_key=os.getenv("OPENROUTER_API_KEY")
client=OpenAI(api_key=api_key,base_url="https://openrouter.ai/api/v1")

#question=input("Ask your programming question: ")
#Exercise 1:
res=client.chat.completions.create(
    model="openrouter/free",
    messages=[
      
        {
        "role": "system",
        "content": "you are a java professor who answers in simple French and with simple examples."
        },
        {
        "role": "user",
        "content": "What's opp in java?"
        }
    ])    
  
print("\nAi answer:")
print(res.choices[0].message.content)
