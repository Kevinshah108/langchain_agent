import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(groq_api_key=os.getenv("GROQ_API_KEY"), model_name="llama-3.3-70b-versatile", temperature = 0.0)

prompt = PromptTemplate(input_variables = ["topic", "tone", "target_audience"], template = """
You are an AI assistant optimized to write linkedIn posts.
Write a professional post about {topic}.
tone: {tone}
targeted_audience: {targeted_audience}.
Also add emojis and hashtags.""")

topic = input("Topic: ")
tone = input("Tone: ")
audience = input("Target Audience: ")

final_prompt = prompt.format(
    topic = topic,
    tone = tone,
    target_audience = audience
)

response = llm.invoke(final_prompt)

print("LinkedIn Post")
print(response.content)

