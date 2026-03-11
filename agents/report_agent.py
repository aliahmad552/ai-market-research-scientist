from typing import List, Dict
from pydantic import BaseModel, Field
import os
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint


# -------------------------
# LLM
# -------------------------

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-7B-Instruct",
    temperature=0.2,
    max_new_tokens=1024,
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN"),
)

llm = ChatHuggingFace(llm=llm)


# -------------------------
# PYDANTIC SCHEMA
# -------------------------

class ResearchReport(BaseModel):

    title: str = Field(description="Title of the research report")

    summary: str = Field(description="Short executive summary")

    key_insights: List[str] = Field(
        description="Important insights about the topic"
    )

    conclusion: str = Field(description="Final conclusion")


# -------------------------
# OUTPUT PARSER
# -------------------------

parser = PydanticOutputParser(pydantic_object=ResearchReport)


# -------------------------
# PROMPT
# -------------------------

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a professional research analyst. "
            "Write a structured research report based on the verified insights.\n\n"
            "{format_instructions}"
        ),
        (
            "human",
            "Topic: {topic}\n\nVerified Insights:\n{insights}"
        ),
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

def report_node(state: Dict) -> Dict:

    result = chain.invoke(
        {
            "topic": state["topic"],
            "insights": state["verified_insights"]
        }
    )

    parsed = parser.parse(result.content)

    return {
        "final_report": parsed
    }