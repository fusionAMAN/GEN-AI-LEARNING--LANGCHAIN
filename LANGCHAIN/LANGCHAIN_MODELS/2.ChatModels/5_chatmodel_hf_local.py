from langchain_huggingface import HuggingFacePipeline, ChatHuggingFace
from dotenv import load_dotenv

load_dotenv()

llm=HuggingFacePipeline.from_model_id(
    model_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation",
    pipeline_kwargs= dict(
        temperature=0.5,
        max_new_token=100
    )
)

model=ChatHuggingFace(llm=llm)
result=model.invoke("what is the capital of India")

print(result.content)

# run this file then it take around 4,78 gb to download in local. And required GPU for fast computation