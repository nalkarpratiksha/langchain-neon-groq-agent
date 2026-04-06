import os
import psycopg2
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from psycopg2.extras import RealDictCursor

load_dotenv()

CONNECTION_URI = os.environ["NEON_CONNECTION_URI"]


@tool
def run_sql_query(query: str) -> str:
    """Runs a SQL query on the Neon PostgreSQL database."""
    try:
        conn = psycopg2.connect(CONNECTION_URI)
        cur = conn.cursor(cursor_factory=RealDictCursor)
        try:
            cur.execute(query)
            conn.commit()
            try:
                records = cur.fetchall()
                return f"Query result: {records}"
            except psycopg2.ProgrammingError:
                return "Query executed successfully"
        except Exception as e:
            conn.rollback()
            return f"Failed to execute query: {str(e)}"
        finally:
            cur.close()
            conn.close()
    except Exception as e:
        return f"Failed to connect: {str(e)}"


tools = [run_sql_query]
tools_map = {t.name: t for t in tools}

model = ChatGroq(model="llama-3.1-8b-instant", api_key=os.environ["GROQ_API_KEY"])
model_with_tools = model.bind_tools(tools)


def run_agent(user_message: str):
    messages = [
        SystemMessage(content="You are a helpful assistant with access to a Neon PostgreSQL database. Use run_sql_query to execute SQL."),
        HumanMessage(content=user_message),
    ]

    print("Step by Step execution:\n")
    for _ in range(15):
        response = model_with_tools.invoke(messages)
        messages.append(response)

        if response.content:
            print(f"AI: {response.content}\n")

        if not response.tool_calls:
            break

        for tool_call in response.tool_calls:
            name = tool_call["name"]
            args = tool_call["args"]
            print(f"-> Calling {name}({args})")
            try:
                result = tools_map[name].invoke(args)
            except Exception as e:
                result = f"Error: {str(e)}"
            print(f"   Result: {result}\n")
            messages.append(ToolMessage(content=str(result), tool_call_id=tool_call["id"]))


run_agent(
    "Create a table named users (id SERIAL PRIMARY KEY, name TEXT, email TEXT) if it doesn't exist, "
    "insert 10 sample records one by one using separate INSERT statements, "
    "then select all records and print them as a markdown table."
)
