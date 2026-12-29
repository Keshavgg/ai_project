from langchain.agents import create_agent
from langchain.agents.middleware import ModelFallbackMiddleware
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search , scrape_url 
from dotenv import load_dotenv

load_dotenv()

def message_text(message) -> str:
    """Gemini can return content as a list of blocks; always hand back plain text."""
    content = message.content
    if isinstance(content, str):
        return content
    return "\n".join(b if isinstance(b, str) else b.get("text", "") for b in content).strip()

#model setup 
# Tried in order: if one model is overloaded, times out or is out of quota, the next one answers.
MODEL_NAMES = ["gemini-3.8-flash", "gemini-3.5-flash-lite", "gemini-3.6-flash"]
models = [
    ChatGoogleGenerativeAI(model=name, temperature=0, timeout=40, max_retries=1)
    for name in MODEL_NAMES
]
llm = models[0].with_fallbacks(models[1:])


def model_fallback():
    return ModelFallbackMiddleware(*models[1:])


#1st agent 
def build_search_agent():
    return create_agent(
        model = models[0],
        middleware = [model_fallback()],
        tools = [web_search]
    )

#2nd agent 

def build_reader_agent():
    return create_agent(
        model = models[0],
        middleware = [model_fallback()],
        tools = [scrape_url]
    )


#writer chain 

writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional."""),
])

writer_chain = writer_prompt | llm | StrOutputParser()

#critic_chain 

critic_prompt = ChatPromptTemplate.from_messages([
     ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
..."""),
])

critic_chain = critic_prompt | llm | StrOutputParser()

