from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id='meta-llama/Llama-3.2-3B-Instruct',
    task='text-generation',
    provider='featherless-ai'
)
# provider = which company's servers actually run the model's inference.
# Hugging Face itself is mostly a hub (a registry of models).
# It doesn't run every model on its own hardware anymore.
# Instead, it acts as a router/marketplace: several companies
# ("inference providers") host copies of popular open models on their own GPUs,
# and HF forwards your request to one of them using your same HF API token.

model = ChatHuggingFace(llm=llm)

st.header('Reasearch Tool')

user_input = st.text_input('Enter your prompt')

if st.button('Summarize'):
    result = model.invoke(user_input)
    st.write(result.content)


# Orginial code in video using open AI-->

# Original OpenAI version (for reference):
# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv
# import streamlit as st
#
# load_dotenv()
# model = ChatOpenAI()
#
# st.header('Reasearch Tool')
#
# user_input = st.text_input('Enter your prompt')
#
# if st.button('Summarize'):
#     result = model.invoke(user_input)
#     st.write(result.content)
