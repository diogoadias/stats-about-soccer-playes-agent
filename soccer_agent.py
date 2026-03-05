import os
from typing import Dict, Any

from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.agents import create_tool_calling_agent
from langchain.agents import AgentExecutor

class SoccerAnalysisAgent:
    """
    An AI Agent specialized in retrieving and analyzing soccer statistics
    for players and teams using modern tool-calling capabilities.
    """

    def __init__(self, model_name: str = "gpt-4o-mini"):
        self._validate_env()
        
        # 1. Initialize the LLM
        # We use temperature=0 to ensure factual consistency for stats.
        self.llm = ChatOpenAI(model=model_name, temperature=0)

        # 2. Define Tools
        # Tavily is optimized for LLM search. We configure it to look for specific sites.
        self.search_tool = TavilySearchResults(
            max_results=5,
            include_answer=True,
            include_raw_content=True,
            # We can guide the search tool to prioritize these domains in the query context
        )
        self.tools = [self.search_tool]

        # 3. Define the Prompt
        self.prompt = ChatPromptTemplate.from_messages([
            (
                "system",
                "You are a world-class Soccer Analyst and Scout. "
                "Your goal is to provide comprehensive reports on players or teams. "
                "When asked about a player, retrieve: current team, position, age, "
                "recent match ratings (SofaScore/WhoScored style), goals, assists, "
                "strengths, weaknesses, and market value. "
                "When asked about a team, retrieve: league standing, recent form, "
                "top scorers, and key tactical stats. "
                "Always cite your sources implicitly by ensuring data accuracy. "
                "Use the search tool to find the most recent data available."
            ),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}"),
        ])

        # 4. Create the Agent
        self.agent = create_tool_calling_agent(self.llm, self.tools, self.prompt)
        
        # 5. Create the Executor
        self.agent_executor = AgentExecutor(
            agent=self.agent, 
            tools=self.tools, 
            verbose=True
        )

    def _validate_env(self):
        """Ensures necessary API keys are present."""
        if not os.getenv("OPENAI_API_KEY"):
            raise ValueError("OPENAI_API_KEY is not set in environment variables.")
        if not os.getenv("TAVILY_API_KEY"):
            raise ValueError("TAVILY_API_KEY is not set. Get one at tavily.com")

    def analyze(self, query: str) -> str:
        """
        Runs the agent on a specific query.
        """
        try:
            response = self.agent_executor.invoke({"input": query})
            return response["output"]
        except Exception as e:
            return f"Error during analysis: {str(e)}"