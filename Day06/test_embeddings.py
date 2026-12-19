from openai import OpenAI
from dotenv import load_dotenv
import os
from similarity import cosine_similarity

load_dotenv()

# Initialize the OpenAI client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)
# text1="Python is a programming language"
# # text2="Python is used for software development"
# text2="My name is Soumyodeep"

# embedding1=client.embeddings.create(
#     model="nomic-embed-text",
#     input=text1
# ).data[0].embedding

# embedding2=client.embeddings.create(
#     model="nomic-embed-text",
#     input=text2
# ).data[0].embedding

# print("Length of embedding for text1:", len(embedding1))
# # print("Embedding for text1:", embedding1)
# print("Length of embedding for text2:", len(embedding2))
# # print("Embedding for text2:", embedding2)   
# score=cosine_similarity(embedding1, embedding2)
# print("Cosine similarity score between text1 and text2:", score)

def create_embedding(text):
    embedding=client.embeddings.create(
        model="nomic-embed-text",
        input=text
    ).data[0].embedding
    return embedding