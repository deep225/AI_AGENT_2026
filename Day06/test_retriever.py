from retriever import load_documents, retrieve
# doc=load_documents()
# for name,text in doc.items():
#     print(name)
#     print(text)
#     print("*"*40)

file_name,text=retrieve("Python")
print(f"File Name: {file_name}")
print()
print(f"Text: {text}")

