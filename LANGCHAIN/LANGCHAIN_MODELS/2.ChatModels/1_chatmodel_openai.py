from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model='gpt-4', temperature=1.5, max_completion_tokens=10)
# temperature and max_completion_tokens are two important parameters
result=model.invoke("what is capital of India?")

print(result.content)