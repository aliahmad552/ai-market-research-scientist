from typing import List, Dict
from pydantic import BaseModel, Field

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
import os
from logger import logger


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

class ArticleInsights(BaseModel):

    insights: List[str] = Field(
        description="Important insights extracted from the article"
    )


# -------------------------
# OUTPUT PARSER
# -------------------------

parser = PydanticOutputParser(pydantic_object=ArticleInsights)


# -------------------------
# PROMPT
# -------------------------

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a research analyst. Extract important insights from the article.\n\n"
            "{format_instructions}"
        ),
        ("human", "Topic: {topic}\n\nArticle: {article}")
    ]
)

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

def insight_node(state: Dict) -> Dict:

    logger.info("Insight agent running")

    insights = []

    for article in state["articles"]:

        result = chain.invoke(
            {
                "topic": state["topic"],
                "article": article
            }
        )

        parsed = parser.parse(result.content)

        insights.extend(parsed.insights)

    return {"insights": insights}