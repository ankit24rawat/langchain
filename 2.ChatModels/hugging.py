import os
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm=HuggingFaceEndpoint(repo_id='openai/gpt-oss-20b',
     task='text-generation',huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN"))
model = ChatHuggingFace(llm=llm)

result = model.invoke('what is the capital  of india')

print(result.content)