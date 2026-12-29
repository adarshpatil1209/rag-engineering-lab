from langchain_community.document_loaders import PyPDFLoader
loader = PyPDFLoader("ads.pdf")
docs = loader.lazy_load()
print(docs[0])
