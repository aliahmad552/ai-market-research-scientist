# 📊 AI Market Research Scientist

An AI-powered Multi-Agent Research System that automatically generates professional market research reports from a single topic.

This project simulates a team of AI research agents working together using LangGraph orchestration.

The system performs:

- Research planning

- Information analysis

- Insight extraction

- Fact checking

- Report generation

All automatically using LLMs.

## 🚀 Live Demo

User enters a research topic:
```bash
AI Coding Assistants Market
```
The system generates a complete research report:

- Title

- Executive Summary

- Key Insights

- Conclusion

Users can also download the report as Markdown.

## 🧠 AI Agent Workflow

The system uses LangGraph multi-agent orchestration.
```bash
User Topic
    │
    ▼
Planner Agent
    │
    ▼
Search Agent
    │
    ▼
Insight Extraction Agent
    │
    ▼
Fact Checker Agent
    │
    ▼
Report Generator Agent
    │
    ▼
Final Research Report
```
Each agent performs a specialized task.

## 🤖 AI Agents
### 1️⃣ Planner Agent

Generates research questions for the given topic.

Example:
```bash
Topic: AI Coding Assistants Market
```
Planner output:

- Market size

-Key competitors

- Growth trends

- Industry challenges

- Future outlook

### 2️⃣ Search Agent

Collects relevant information or articles related to research questions.

### 3️⃣ Insight Agent

Analyzes the articles and extracts important insights using LLMs.

### 4️⃣ Fact Checker Agent

Verifies insights and removes weak or incorrect information.

### 5️⃣ Report Writer Agent

Generates a structured research report using Pydantic schema.

Output format:

- Title
- Executive Summary
- Key Insights
Conclusion
🏗 System Architecture
```bash
                ┌───────────────────┐
                │       User        │
                └─────────┬─────────┘
                          │
                          ▼
                ┌───────────────────┐
                │ Streamlit Frontend│
                └─────────┬─────────┘
                          │ API
                          ▼
                ┌───────────────────┐
                │   FastAPI Backend │
                └─────────┬─────────┘
                          │
                          ▼
                ┌───────────────────┐
                │  LangGraph Agents │
                └─────────┬─────────┘
                          │
       ┌────────────┬─────────────┬────────────┐
       ▼            ▼             ▼            ▼
 Planner Agent  Search Agent  Insight Agent  Fact Checker
       │
       ▼
 Report Generator
       │
       ▼
 Final Research Report
 ```
## ⚙ Tech Stack
- Backend

- FastAPI

- LangGraph

- LangChain

- Pydantic

- AI Models

- HuggingFace LLM

- Qwen2.5-7B-Instruct

- Mistral-7B-Instruct

- Frontend

- Streamlit

Other Tools

- Python

- Requests

- Dotenv

- Uvicorn

-Logging

## 📁 Project Structure
```bash
market-research-scientist
│
├── agents
│   ├── planner_agent.py
│   ├── search_agent.py
│   ├── insight_agent.py
│   ├── fact_checker_agent.py
│   └── report_agent.py
│
├── graph
│   └── builder.py
│
├── api
│   └── routes.py
│
├── services
│   └── research_service.py
│
├── schemas
│   └── research_schema.py
│
├── frontend
│   └── app.py
│
├── utils
│   └── llm_retry.py
│
├── config.py
├── logger.py
├── main.py
├── requirements.txt
└── README.md
```
## ⚡ Installation
```bash
Clone the repository

git clone https://github.com/yourusername/market-research-scientist.git
```
Move into the folder

cd market-research-scientist
## 🐍 Create Virtual Environment
```bash
python -m venv .venv
```
Activate environment

Windows
```bash
.venv\Scripts\activate
```
Linux / Mac
```bash
source .venv/bin/activate
```
### 📦 Install Dependencies
```bash
pip install -r requirements.txt
```
### 🔑 Environment Variables

Create .env
```bash
HUGGINGFACEHUB_API_TOKEN=your_token_here
MODEL_NAME=mistralai/Mistral-7B-Instruct-v0.3
🚀 Run Backend
uvicorn main:app --reload
```
Open API docs:
```bash
http://127.0.0.1:8000/docs
```
🖥 Run Frontend

Open another terminal:
```bash
streamlit run frontend/app.py
```
📡 API Endpoint
POST
```bash
/research
Request
{
  "topic": "AI coding assistants market"
}
```
Response
```bash
{
  "report": {
    "title": "AI Coding Assistants Market",
    "summary": "...",
    "key_insights": [
      "Insight 1",
      "Insight 2"
    ],
    "conclusion": "..."
  }
}
```
### 📥 Download Research Report

The Streamlit UI allows users to download the report as:

research_report.md
### ⚠ Common Errors
HuggingFace 503 Error

Cause:

Service Temporarily Unavailable

Fix:

Add retry logic

Use stable model

Reduce request frequency

Backend Connection Error
httpx.ConnectError

Solution:

Make sure backend is running:
```bash
uvicorn main:app --reload
```
🔮 Future Improvements

Possible upgrades:

- PDF report generation

- Research citations

- Async agents

- Parallel research

- Vector database

- Web search APIs

- LangSmith tracing

- Streaming research progress

- Multi-topic research

## 👨‍💻 Author

Ali Ahmad

AI Engineer | LLMOps Developer

## ⭐ Support

If you like this project, please ⭐ the repository.

### 📜 License

MIT License