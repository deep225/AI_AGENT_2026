from openai import OpenAI
from dotenv import load_dotenv
import os
from similarity import cosine_similarity
from retriever import load_documents
from test_embeddings import create_embedding

documents = load_documents()
document_embeddings = {name: create_embedding(text) for name, text in documents.items()}

load_dotenv()
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)
print("=" * 40)
print("My Assistant initialized. Type 'exit' or 'quit' to end the conversation.")   
print("=" * 40)

while True:
    user_input = input("\nYou: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")        
        break

    user_embedding = create_embedding(user_input)
    best_score=-1
    best_doc=None
    for name, embedding in document_embeddings.items():
        score=cosine_similarity(user_embedding, embedding)
        if score>best_score:
            best_score=score
            best_doc=name
    context=documents[best_doc]
    prompt=f"Based on the following document, please answer the user's question.\n\nDocument: {context}\n\nUser's question: {user_input}"  
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    print("AI:", response.choices[0].message.content)