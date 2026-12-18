# from langchain_community.document_loaders import TextLoader

# loader =TextLoader('cricket.txt', encoding='utf-8')

# docs=loader.load()

# print(docs)

# print(type(docs))

# print(docs[0])

# print(type(docs[0]))

# print(docs[0].page_content)

# print(docs[0].metadata)
from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

prompt= PromptTemplate(
    template='Genrate summary of the following poem- \n{poem}',
    input_variables=['poem']
)

model = ChatGoogleGenerativeAI(model='gemini-3.1-flash-lite')

parser= StrOutputParser()

loader= TextLoader('cricket.txt', encoding='utf-8')

docs=loader.load()

chain=prompt| model| parser

result=chain.invoke({'poem':docs[0].page_content})

print(result)