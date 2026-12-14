
import os
from django.conf import settings
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_ollama import ChatOllama

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db_path = os.path.join(settings.BASE_DIR, 'WildscanAi')

db = Chroma(
    persist_directory=db_path,
    embedding_function=embeddings
)

llm = ChatOllama(
    model="qwen2.5:1.5b-instruct",
    temperature=0.3,
    keep_alive="10m",
    num_predict=150
)
