from dotenv import load_dotenv
from langchain.agents import initialize_agent, AgentType
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from tavily import TavilyClient
import os

load_dotenv()

tavily=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def create_agent(tools, llm):
    return initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True)

@tool
def search(query: str) -> str:
    """
     Tool that searches over internet
     Args:
         query (str): The search query
     Returns:   str: The search results
     
    """
    print(f"Searching for: {query}")
    response = tavily.search(query=query)
    print(f"Search results: {response}")
    return response

llm = ChatOpenAI(model="gpt-4o-mini")
tools = [search]
agent = create_agent(tools, llm)

def main():
    print("Hello from langchain-searchagent!")
    result = agent.run("what is the weather in delhi?")
    print(result)


if __name__ == "__main__":
    main()
