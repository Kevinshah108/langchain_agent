import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq


load_dotenv()

llm = ChatGroq(groq_api_key = os.getenv("GROQ_API_KEY"), model_name="llama-3.3-70b-versatile", temperature=0.0)

prompt = PromptTemplate(input_variables = ["commentator","match_situation", "batsman_on_strike", "balls", "runs_required", "baller_name"], template = """
You are a famous cricket commentator named {commentator}.

Comment on the current match situation:

- Match Situation: {match_situation}
- Batsman on Strike: {batsman_on_strike}
- Balls Remaining: {balls}
- Baller Name: {baller_name}
- Runs Required: {runs_required}

Give an exciting live commentary response in 150 or 200 words.
""")


commentator = input("Commentator: "),
situation = input("Match Situation: "), 
batsman = input("Batsman on strike: "),
balls = input("Balls Remaining: "),
baller = input("Baller Name: "), 
runs= input("Runs Required: ")

final_prompt = prompt.format(
    commentator = commentator,
    match_situation = situation, 
    batsman_on_strike = batsman, 
    balls = balls, 
    baller_name = baller,
    runs_required = runs
)

response = llm.invoke(final_prompt)


print("Live Cricket Commentary")
print(response.content)


