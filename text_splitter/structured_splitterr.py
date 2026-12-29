from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("ads.pdf")
documents = loader.load()


splitter=RecursiveCharacterTextSplitter(
    chunk_size=400,
    chunk_overlap=0 )

chunks = splitter.split_documents(documents)
print(chunks)
print(len(chunks))