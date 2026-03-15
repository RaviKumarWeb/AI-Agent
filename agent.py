from langchain_groq import ChatGroq
from langchain_classic.agents import create_react_agent, AgentExecutor
from langchain_classic import hub
from tools import get_search_tool, get_scraper_tool, get_report_writer_tool
from prompts import AGENT_SYSTEM_PROMPT
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    groq_api_key=os.environ["GROQ_API_KEY"],
    temperature=0
)

# Initialize tools
search_tool = get_search_tool()
scraper_tool = get_scraper_tool()
writer_tool = get_report_writer_tool(llm)

tools = [search_tool, scraper_tool, writer_tool]

# Get ReAct prompt template from LangChain hub
react_prompt = hub.pull("hwchase17/react")

# Create Agent
agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=react_prompt
)

# Agent executor
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,      # shows ReAct loop thinking
    max_iterations=10  # prevents infinite loops
)

if __name__ == "__main__":
    result = agent_executor.invoke({
        "input": f"{AGENT_SYSTEM_PROMPT}\n\nResearch topic: Bitcoin price predictions 2026"
    })
    print("\n--- FINAL REPORT ---")
    print(result["output"])