from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_pages(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=900,
        chunk_overlap=150
    )
    return splitter.split_documents(documents)
