from vectorstore import load_chroma
from llm import get_llm

def process_user_query(query: str):
    vectordb = load_chroma()
    retriever = vectordb.as_retriever(search_kwargs={"k": 4})
    docs = retriever.invoke(query)
    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
Answer the question using ONLY the context below.
If the answer is not present, say "I don't know".

Context:
{context}

Question:
{query}

Answer:
"""
    llm = get_llm()
    response = llm.invoke(prompt)
    print("\nAnswer:\n", response.content)


if __name__ == "__main__":
    user_query = "4 pillairs of oops"
    process_user_query(user_query)