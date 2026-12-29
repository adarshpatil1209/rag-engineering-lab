from langchain_text_splitters import RecursiveCharacterTextSplitter,Language 

text="""class Student:
    def __init__(self, name, course):
        self.name = name
        self.course = course

    def introduce(self):
        return f"Hi, I am {self.name} and I am studying {self.course}."

student1 = Student("Aarav", "Computer Science")
print(student1.introduce())
"""


splitter=RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=400,
    chunk_overlap=0 )
chunks = splitter.split_text(text)
print(chunks)
print(len(chunks))