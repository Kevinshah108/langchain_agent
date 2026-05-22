import os
import streamlit as st
from dotenv import load_dotenv

from langchain_groq import ChatGroq

from langchain.agents import initialize_agent
from langchain.agents import Tool
from langchain.agents.agent_types import AgentType

load_dotenv()

GROQ_API_KEY = os.getenv("Groq_API_KEY")

llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.3-70b-versatile"
)


def calculator_tool(query):

    numbers = [int(num) for num in query.split() if num.isdigit()]

    total = sum(numbers)

    return f"Estimated budget is ₹{total}"


def travel_tool(query):
    return f"Travel suggestion generated for: {query}"


tools = [

    Tool(
        name="Calculator",
        func=calculator_tool,
        description="Useful for budget calculations"
    ),

    Tool(
        name="TravelGuide",
        func=travel_tool,
        description="Useful for travel recommendations"
    )

]

agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

st.title("AI Travel Agent")

query = st.text_input("Ask Your Question")


if st.button("Run Agent"):

    if query:

        with st.spinner("Agent Thinking..."):

            response = agent.run(query)

            st.write(response)

    else:
        st.warning("Please enter a question")