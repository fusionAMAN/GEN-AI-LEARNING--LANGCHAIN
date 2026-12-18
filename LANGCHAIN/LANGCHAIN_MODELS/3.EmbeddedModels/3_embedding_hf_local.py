from langchain_huggingface import HuggingFaceEndpointEmbeddings
#to run in local change in line 1 is-
# from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
load_dotenv()

embedding= HuggingFaceEndpointEmbeddings(model='sentence-transformers/all-MiniLM-L6-v2')
#to run local change in line 5-
# embedding= HuggingFaceEmbeddings(model_name='')
text= "Delhi is the capital of India"

vector=embedding.embed_query(text)

print(str(vector))