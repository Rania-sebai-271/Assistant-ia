from dotenv import load_dotenv
from openai import OpenAI
import os
load_dotenv()
api_key=os.getenv("OPENROUTER_API_KEY")
client=OpenAI(api_key=api_key,base_url="https://openrouter.ai/api/v1")
'''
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
'''
#Exercise 2:
#convesation history
messages=[
      
        {
        "role": "system",
        "content": "you are a friendly AI assistant who answers in simple French."
        }
                
    ]
messages.append(
    {
        "role": "user",
        "content": "My name is Rania and I'm 24 years old"
    })

res=client.chat.completions.create(
    model="openrouter/free",
    messages=messages
 
)
answer=res.choices[0].message.content
print("\nAi:",answer)
#save the conversation history
messages.append(
    
    {
        "role": "assistant",
        "content": answer
    }
)


#second question
messages.append(
    {
        "role": "user",
        "content": "What's my name and how old am I?"
    }
)
res2=client.chat.completions.create(
    model="openrouter/free",
    messages=messages
)
print("\nAi:",res2.choices[0].message.content)
