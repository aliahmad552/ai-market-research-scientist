from typing import List, Dict
from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
import os
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from logger import logger

load_dotenv()
# -------------------------
# LLM
# -------------------------

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-7B-Instruct",
    temperature=0.2,
    max_new_tokens=512,
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN"),
)

llm = ChatHuggingFace(llm=llm)


# -------------------------
# PYDANTIC SCHEMA
# -------------------------

class ResearchQuestions(BaseModel):
    research_questions: List[str] = Field(
        description="Five research questions about the topic"
    )


# -------------------------
# OUTPUT PARSER
# -------------------------

parser = PydanticOutputParser(pydantic_object=ResearchQuestions)


# -------------------------
# PROMPT
# -------------------------

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a professional research planner. "
            "Generate 5 research questions about the given topic.\n\n"
            "{format_instructions}"
        ),
        ("human", "Topic: {topic}")
    ]
)


# Inject format instructions
prompt = prompt.partial(
    format_instructions=parser.get_format_instructions()
)


# -------------------------
# CHAIN
# -------------------------

chain = prompt | llm


# -------------------------
# NODE
# -------------------------

def planner_node(state: Dict) -> Dict:

    logger.info("Planner agent running")

    topic = state["topic"]

    result = chain.invoke(
        {
            "topic": topic
        }
    )

    parsed = parser.parse(result.content)

    return {
        "research_questions": parsed.research_questions
    }