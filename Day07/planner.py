from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Initialize the OpenAI client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def choose_tool(user_input):
    planner__prompt = f"""
You are a AI planner.
Avialable tools:
1. current_time : Use this tool to get the current time.
2. roll_dice : Use this tool to generate a secure password.
3. generate_password : Use this tool to roll a dice and get a random number between 1 and 6.
Based on the user's input, determine which tool is most appropriate to use. Returrn only the tool name.
If no tool is appropriate, return : None
User's input: {user_input}
"""
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {"role": "system", "content": "You are a helpful AI planner."},
            {"role": "user", "content": planner__prompt}
        ]
    )
    return response.choices[0].message.content
