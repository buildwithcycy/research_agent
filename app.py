import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables FIRST before any imports that might use them
load_dotenv()

# Configure the Streamlit page
st.set_page_config(page_title="Research Agent", page_icon="🔍", layout="centered")

# Basic check
if not os.environ.get("TAVILY_API_KEY") or not os.environ.get("OPENAI_API_KEY"):
    st.warning("Warning: Missing API keys in .env. The agent might not work correctly.")

# Import parts that use LangChain/OpenAI
from graph import advanced_agent

st.title("Research Agent 🔍")
st.write("Enter a research topic and let the AI compile a comprehensive report for you.")

topic = st.text_input("Research Topic", "Impact of climate change on agricultural yield in Sub-Saharan Africa")

if st.button("Run Research", type="primary"):
    with st.spinner("Researching... This may take a few minutes depending on the complexity of the topic."):
        initial_state = {"topic": topic, "iterations": 0}
        
        try:
            # Run the agent
            result = advanced_agent.invoke(initial_state)
            
            st.success(f"Research completed in {result.get('iterations', 1)} iterations!")
            
            st.markdown("## Generated Report")
            st.markdown(result.get("report", "No report generated."))
            
        except Exception as e:
            st.error(f"An error occurred during research: {str(e)}")
