from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema

#Found it: langchain 1.4.0 no longer ships langchain.output_parsers — 
# in the LangChain 1.x split, all the legacy pieces (including StructuredOutputParser/ResponseSchema) 
# moved into a separate langchain-classic package. That's why the import fails with ModuleNotFoundError.
#I have two ways to fix it — install langchain-classic and 
# keep the code as-is, or rewrite it with the modern approach (with_structured_output + Pydantic/TypedDict, 
# which LangChain now recommends over StructuredOutputParser).
load_dotenv()

# Define the model
llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)


schema = [
    ResponseSchema(name='fact_1', description='Fact 1 about the topic'),
    ResponseSchema(name='fact_2', description='Fact 2 about the topic'),
    ResponseSchema(name='fact_3', description='Fact 3 about the topic'),
]

parser = StructuredOutputParser.from_response_schemas(schema)

template = PromptTemplate(
    template='Give 3 fact about {topic} \n {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)

chain = template | model | parser

result = chain.invoke({'topic':'black hole'})

print(result)