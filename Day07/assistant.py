from openai import OpenAI
from dotenv import load_dotenv
import os
from planner import choose_tool
from tools import *

# Load environment variables from .env file
load_dotenv()

# Initialize the OpenAI client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)
print("*"*40)
print("Chat initialized. Type 'exit' or 'quit' to end the conversation.")
print("*"*40)

while True:
    print("Now, Please Enter your question")
    user_input = input("\nYou: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")
        break
    tool=choose_tool(user_input)
    if tool=="current_time":
        result=current_time()
    elif tool=="generate_password":
        result=generate_password()  
    elif tool=="roll_dice":
        result=roll_dice()
    else:
        result=None
    promt=f"""
The user asked: {user_input}
The AI planner suggested using the tool: {tool}
Answer the user naturally,don't add any extra information from your side. If the result is None, then answer the user from LLM model."""
        
    response = client.chat.completions.create(
                model=os.getenv("MODEL"),
                messages=[{"role": "system", "content":"You are a helpful Assistant."},
                          {"role": "user", "content": promt}]
            )
    print("AI:", response.choices[0].message.content)

