from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader("https://www.dyson.in/airwrap-id-multi-styler-dryer-prussian-blue-rich-copper")
docs = loader.load()

for document in docs:
    print(document.metadata)
print(len(docs))