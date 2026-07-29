
from dotenv import load_dotenv
load_dotenv()

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint


llm = HuggingFaceEndpoint(
        repo_id= "deepseek-ai/DeepSeek-V4-Flash",
        temperature=0.7,
        
    )

model = ChatHuggingFace(llm=llm)
response = model.invoke("Hello, how are you?")
print(response.content)