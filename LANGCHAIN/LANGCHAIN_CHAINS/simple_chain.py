from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()

model= ChatGoogleGenerativeAI(model='gemini-3.1-flash-lite')

prompt= PromptTemplate(
    template='write 5 intresting fact about{topic}',
    input_variables=['topic']
)

parser=StrOutputParser()

chain= prompt | model | parser

result=chain.invoke({'topic':'cricket'})

print(result)

chain.get_graph().print_ascii()