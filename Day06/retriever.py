from pathlib import Path
def load_documents():
    documenets={}
    folder=Path("Knowledge")
    for file in folder.glob("*.txt"):
        print(f"Loading file: {file.name}")
        documenets[file.name]=file.read_text(encoding="utf-8")
    return documenets
    