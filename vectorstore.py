from langchain_chroma import Chroma
from embedder import get_embedding_model

def store_in_chroma(chunks):
    embedding_model = get_embedding_model()
    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory="./chroma_db"
    )
    vectordb.persist()

def load_chroma():
    embedding_model = get_embedding_model()
    return Chroma(
        persist_directory="./chroma_db",
        embedding_function=embedding_model
    )
