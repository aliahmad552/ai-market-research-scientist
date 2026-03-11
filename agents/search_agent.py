from langchain_community.tools.tavily_search import TavilySearchResults
from logger import logger
from dotenv import load_dotenv
from config import OPENAI_API_KEY, TAVILY_API_KEY
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

llm = HuggingFaceEndpoint(
    model="Qwen/Qwen2.5-7B-Instruct"
)
llm = ChatHuggingFace(llm=llm)

search = TavilySearchResults(k=5,api_key=TAVILY_API_KEY)


def search_node(state):

    logger.info("Search agent running")

    urls = []

    for q in state["research_questions"]:

        results = search.invoke({"query": q})

        for r in results:
            urls.append(r["url"])

    return {"urls": urls}