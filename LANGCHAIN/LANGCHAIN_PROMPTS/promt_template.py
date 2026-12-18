import os
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate,load_prompt
import streamlit as st

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id='meta-llama/Llama-3.2-3B-Instruct',
    task='text-generation',
    provider='featherless-ai'
)

model = ChatHuggingFace(llm=llm)
load_dotenv()


st.header('Reasearch Tool')

paper_input = st.selectbox( "Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"] )

style_input = st.selectbox( "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"] ) 

length_input = st.selectbox( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )

# PromptTemplate: a reusable prompt with placeholders (e.g. {paper_input}) that get
# filled in at runtime with real values, instead of hardcoding/f-string-ing the prompt.
# load_prompt() reads a PromptTemplate that was previously saved to a JSON file
# (see template.json) so the template can be edited/reused without touching this code.
template_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.json')
template = load_prompt(template_path)



if st.button('Summarize'):
    # '|' chains the template into the model (LCEL): template.invoke(vars) formats
    # the prompt string, then that string is passed straight into model.invoke().
    chain = template | model
    result = chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    })
    st.write(result.content)