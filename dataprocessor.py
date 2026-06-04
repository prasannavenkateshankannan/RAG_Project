from pdfreader import read_pdf
from chunker import chunk_pages
from vectorstore import store_in_chroma

pdf_path = "./resources/JD_Cognizant Ace Team program.pdf"

def run():
    documents = read_pdf(pdf_path)
    chunks = chunk_pages(documents)
    store_in_chroma(chunks)

if __name__ == "__main__":
    run()
