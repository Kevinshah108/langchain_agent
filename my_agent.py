import os
import math
from dotenv import load_dotenv

from langchain.tools import tool
from langchain_groq import ChatGroq

load_dotenv()

GROQ_API_KEY = os.getenv("Groq_API_KEY")

@tool
def calculator(expression: str) -> str:
    """
    Evaluate mathematical expressions.
    """

    try:
        result = eval(
            expression,
            {"math": math, "__builtins__": {}}
        )

        return str(result)

    except Exception as e:
        return f"Calculation Error: {e}"


@tool
def lookup_user(user_id: int) -> str:
    """
    Lookup user details.
    """

    mock_db = {
        42: "Name: Alice Johnson, Role: Senior Engineer, Access: Admin",
        85: "Name: Bob Smith, Role: Data Analyst, Access: Standard",
    }

    return mock_db.get(
        int(user_id),
        f"User ID {user_id} not found."
    )


tools = [calculator, lookup_user]

llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model="llama-3.3-70b-versatile",
    temperature=0
)

llm_with_tools = llm.bind_tools(tools)

if __name__ == "__main__":

    print("\n🤖 Groq AI Agent Started!")
    print("Type 'exit' to quit.\n")

    while True:

        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        try:

            response = llm_with_tools.invoke(user_input)

            if response.tool_calls:

                for tool_call in response.tool_calls:

                    tool_name = tool_call["name"]
                    tool_args = tool_call["args"]

                    if tool_name == "calculator":

                        result = calculator.invoke(tool_args)

                    elif tool_name == "lookup_user":

                        result = lookup_user.invoke(tool_args)

                    else:
                        result = "Unknown Tool"

                    print(f"\nTool Result: {result}")

            else:
                print(f"\nAgent: {response.content}")

        except Exception as e:
            print(f"\nError: {e}")