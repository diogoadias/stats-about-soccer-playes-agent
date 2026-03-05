import pytest
from unittest.mock import patch

from soccer_agent import SoccerAnalysisAgent

@pytest.fixture
def mock_env_vars(monkeypatch):
    """A pytest fixture to mock environment variables for tests."""
    monkeypatch.setenv("OPENAI_API_KEY", "test_openai_key")
    monkeypatch.setenv("TAVILY_API_KEY", "test_tavily_key")

def test_agent_initialization_success(mock_env_vars):
    """
    Unit Test: Verifies that the SoccerAnalysisAgent initializes correctly
    when all environment variables are set.
    """
    agent = SoccerAnalysisAgent()
    assert agent.llm is not None
    assert agent.agent_executor is not None
    assert len(agent.tools) == 1, "Should have exactly one search tool."

def test_initialization_fails_without_openai_key(mock_env_vars, monkeypatch):
    """
    Unit Test: Ensures the agent raises a ValueError if the OpenAI key is missing.
    """
    monkeypatch.delenv("OPENAI_API_KEY")
    with pytest.raises(ValueError, match="OPENAI_API_KEY is not set"):
        SoccerAnalysisAgent()

def test_initialization_fails_without_tavily_key(mock_env_vars, monkeypatch):
    """
    Unit Test: Ensures the agent raises a ValueError if the Tavily key is missing.
    """
    monkeypatch.delenv("TAVILY_API_KEY")
    with pytest.raises(ValueError, match="TAVILY_API_KEY is not set"):
        SoccerAnalysisAgent()

@patch('soccer_agent.AgentExecutor')
def test_analyze_method_calls_executor(MockAgentExecutor, mock_env_vars):
    """
    Integration Test (Mocked): Verifies that the `analyze` method correctly
    invokes the agent executor with the user's query.
    """
    # Arrange: Configure the mock to return a predictable response
    mock_executor_instance = MockAgentExecutor.return_value
    mock_executor_instance.invoke.return_value = {"output": "Mocked analysis of player."}

    # Act: Instantiate the agent and call the method
    agent = SoccerAnalysisAgent()
    query = "Detailed report on Jude Bellingham"
    result = agent.analyze(query)

    # Assert: Check that the mock was called correctly and the result is as expected
    mock_executor_instance.invoke.assert_called_once_with({"input": query})
    assert result == "Mocked analysis of player."