from pathlib import Path
def load_documents():
    documenets={}
    folder=Path("Knowledge")
    for file in folder.glob("*.txt"):        
        documenets[file.name]=file.read_text(encoding="utf-8")
    return documenets

def retrieve(question):
    documents=load_documents()
    question_lower=question.lower()
    for name,text in documents.items():
        if question_lower in text.lower():
            return name,text
    return None,None
