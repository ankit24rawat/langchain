import os
from dotenv import load_dotenv
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.llms import HuggingFaceEndpoint

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id='sentence-transformers/all-MiniLM-L6-v2',
    task='feature-extraction',
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN")
)

embedding = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

text = 'what is your name'
vector = embedding.embed_query(text)

print(vector)
