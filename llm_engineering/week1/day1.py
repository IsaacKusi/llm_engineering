
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(override=True)

api_key = os.getenv("OPENAI_API_KEY")

openai = OpenAI(api_key=api_key)

product_name = "iPhone 15"

message = f"hello gpt, this is my first message to you! I want to sell you {product_name}"


def respones_to_message(message):
    messages = [{"role":"user", "content":message}]
    return openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

# response = openai.chat.completions.create(
#     model="gpt-4o-mini",
#     messages=messages
# )

# print(respones_to_message(message).choices[0].message.content)

system_prompt = "You are a helpful assistant that can answer questions and help with tasks."

user_prompt = "What is the capital of France?"

messages = [
    {"role" : "system", "content":"you are a helpful assistant that can answer questions and help with tasks."}, 
    {"role": "user", "content": "What is the capital of France?"}
]

response = openai.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages
)

print(response.choices[0].message.content)