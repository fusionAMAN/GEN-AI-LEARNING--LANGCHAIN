from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
load_dotenv()

model= ChatAnthropic(model='claude-sonnet')
result=model.invoke("what is the capital of Inida?")

print(result.content)