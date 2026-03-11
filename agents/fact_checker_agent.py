from typing import List, Dict
from pydantic import BaseModel, Field
import os
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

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

model = ChatHuggingFace(llm=llm)


# -------------------------
# PYDANTIC SCHEMA
# -------------------------

class VerifiedInsights(BaseModel):

    verified_insights: List[str] = Field(
        description="List of verified research insights"
    )


# -------------------------
# OUTPUT PARSER
# -------------------------

parser = PydanticOutputParser(pydantic_object=VerifiedInsights)


# -------------------------
# PROMPT
# -------------------------

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a fact-checking research analyst. "
            "Verify the insights and remove incorrect ones.\n\n"
            "{format_instructions}"
        ),
        ("human", "Topic: {topic}\nInsights: {insights}")
    ]
)

prompt = prompt.partial(
    format_instructions=parser.get_format_instructions()
)


# -------------------------
# CHAIN
# -------------------------

chain = prompt | model


# -------------------------
# NODE
# -------------------------

def fact_checker_node(state: Dict) -> Dict:

    logger.info("Fact checker running")

    result = chain.invoke(
        {
            "topic": state["topic"],
            "insights": state["insights"]
        }
    )

    parsed = parser.parse(result.content)

    return {
        "verified_insights": parsed.verified_insights
    }