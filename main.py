import os
from dotenv import load_dotenv

# Load environment variables from .env file FIRST before any imports that might use them
load_dotenv()

# Basic check
if not os.environ.get("TAVILY_API_KEY") or not os.environ.get("OPENAI_API_KEY"):
    print("Warning: Missing API keys in .env")

# Now import parts that use LangChain/OpenAI
from graph import advanced_agent
from tools import save_report

def main():
    print("Starting research agent...")
    initial_state = {"topic": "Impact of climate change on agricultural yield in Sub-Saharan Africa", "iterations": 0}
    
    # Run the agent
    result = advanced_agent.invoke(initial_state)

    print(f"Research completed in {result.get('iterations', 1)} iterations")
    print(f"Report length: {len(result.get('report', ''))} characters")

    # Save the report
    save_msg = save_report.invoke(result['report'])
    print(save_msg)

if __name__ == "__main__":
    main()
