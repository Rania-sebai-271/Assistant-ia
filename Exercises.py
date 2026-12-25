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
'''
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
'''
#Exercise 3:
'''
while True:
    question=input("Ask your programming question: ")
    if question=="/exit":
        print("Goodbye!")
        break

    messages=[
        
        {
            "role": "system",
            "content": "you are an Ai assistant who answers questions in a friendly way"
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
            )
                    
    except Exception as e:
        print("Error:",e)
    print(response.choices[0].message.content)
'''
#Exercise 4:
while True:
    question=input("\nAsk your programming question: ")
    if question=="/exit":
        print("Goodbye!")
        break
    
    messages=[
        {
            "role": "system",
            "content": "you are a java teacher explain cncepts in simple french  without  examples."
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
            content= chunk.choices[0].delta.content
            if content is not None:
                print(content,end="",flush=True)
            
       
                
    except Exception as e:
        print("Error:",e)