from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm= HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation"
)
''' 
NOte-
TinyLlama/TinyLlama-1.1B-Chat-v1.0 isn't hosted by any provider for the chat_completion task,
so the request is rejected — this has nothing to do with your API key.
Swapped the model to meta-llama/Llama-3.1-8B-Instruct since TinyLlama isn't hosted by any 
HF Inference Provider for chat completions.
'''
model= ChatHuggingFace(llm=llm)
result=model.invoke("what is the capital of India?")

print(result.content)