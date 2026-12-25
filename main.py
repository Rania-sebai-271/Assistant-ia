from dotenv import load_dotenv
from openai import OpenAI
import os
load_dotenv()
api_key=os.getenv("OPENROUTER_API_KEY")
client=OpenAI(api_key=api_key,base_url="https://openrouter.ai/api/v1")


print("Ai assistant started!")
print("Type /exit to stop the conversation")

#system prompt:
system_message= {
    "role": "system",
    "content": "You are a helpful assistant who answers in simple french."
}
memory=[]
while True:
    question=input("Ask your programming question: ")
    if question.strip().lower()=="/exit":
        print("Goodbye!")
        break
    memory.append({
        "role": "user",
        "content": question
    })
    #Send system prompt + conversation history to the model
    messages=[system_message]+memory

    try:
        res=client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            stream= True
        )
        answer=""
        for chunk in res:
            content= chunk.choices[0].delta.content
            if content is not None:
                print(content,end="",flush=True)

        #Append the answer to the conversation history
        memory.append({
            "role": "assistant",
            "content": answer
        })    

    except Exception as e:
    #Remove the last user message from memory if ther's an error
        memory.pop()
        print("Error:",e)