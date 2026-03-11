import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("HUGGINGFACEHUB_API_TOKEN")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")