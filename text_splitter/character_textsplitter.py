from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("ads.pdf")
documents = loader.load()

splitter = CharacterTextSplitter(
    separator=" ",
    chunk_size=100,
    chunk_overlap=0
)
chunks = splitter.split_documents(documents)
print(chunks[0].page_content)
