from langchain_community.document_loaders import TextLoader

loader = TextLoader("lebron.txt", encoding="utf8")

docs = loader.load()

print(docs)