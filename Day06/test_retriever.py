from retriever import load_documents
doc=load_documents()

for name,text in doc.items():
    print(name)
    print(text)
    print("*"*40)

