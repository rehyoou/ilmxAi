# search.py
from langchain.embeddings import SentenceTransformerEmbeddings
from langchain.vectorstores import Chroma

EMB_MODEL = "all-MiniLM-L6-v2"
PERSIST_DIR = "chroma_db"


def load_vectorstore():
    embeddings = SentenceTransformerEmbeddings(model_name=EMB_MODEL)
    vectordb = Chroma(persist_directory=PERSIST_DIR, collection_name="books_collection", embedding_function=embeddings)
    retriever = vectordb.as_retriever(search_kwargs={"k": 5})
    return retriever


if __name__ == "__main__":
    retriever = load_vectorstore()
    while True:
        q = input("Query (or 'exit'): ")
        if q.lower() in ("exit", "quit"):
            break
        docs = retriever.get_relevant_documents(q)
        print("--- RESULTS ---")
        for i, d in enumerate(docs, 1):
            meta = d.metadata
            print(f"[{i}] Source: {meta.get('source')}  |  Page: {meta.get('page')}")
            text = d.page_content
            print(text[:1500])
            print("\n---\n")
