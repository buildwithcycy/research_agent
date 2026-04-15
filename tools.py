from langchain.tools import tool
from tavily import TavilyClient
from tenacity import retry, stop_after_attempt, wait_exponential
import logging

logger = logging.getLogger(__name__)

@tool
def web_search(query: str) -> str:
    """Search the web for current information on a topic."""
    client = TavilyClient()
    response = client.search(query, max_results=3)
    return "\n\n".join([f"Source: {r['url']}\nContent: {r['content']}" for r in response['results']])

@tool
def save_report(content: str, filename: str = "research_report.md") -> str:
    """Save the research report to a file."""
    with open(filename, 'w') as f:
        f.write(content)
    return f"Report saved to {filename}"

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))
def safe_tool_execution(tool_func, *args, **kwargs):
    """Execute a tool with retry logic."""
    try:
        return tool_func(*args, **kwargs)
    except Exception as e:
        logger.error(f"Tool execution failed: {e}")
        raise
