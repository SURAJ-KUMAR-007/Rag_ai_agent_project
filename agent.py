#our agent brain
"""
What this does (in plain words):
choose_tool() → asks LLM:
“Here are my tools. Which one should I use for this question?”
LLM answers with JSON.

run_agent():
Gets the JSON plan
Calls the matching Python tool
Then asks LLM: “User asked X. Tool output is Y. Answer nicely.”

This is exactly LLM-based tool selection ✅


"""
import json

from llm_client import ask_llm, ask_llm_messages
from tools.calculator import calculator_tool
from tools.weather import weather_tool
from tools.search_tool import search_tool
from tools.rag_tool import rag_search_tool


TOOL_SELECTION_SYSTEM_PROMPT = """
You are a tool-routing assistant.

You have access to these tools:

1) calculator
   - Use this when the user asks to do any math or arithmetic:
       add, subtract, multiply, divide, percentage, expressions like (3+3)*3.
   - It accepts ONLY a clean math expression string, e.g. "2+2", "10 * 5", "100/4".
   - Do NOT include extra words like "calculate", "evaluate", "solve", "please", etc.
   Example:
      User: "evaluate (3+3)*3"
      Your JSON:
      { "tool": "calculator", "arguments": "(3+3)*3" }

2) weather
   - Use when the user asks about weather in a city.
   - It accepts a city name string, e.g. "Delhi", "London".
   Example:
      { "tool": "weather", "arguments": "Delhi" }

3) search
   - Use ONLY for searching very small local JSON facts (a tiny knowledge base).
   - It accepts a single keyword string, e.g. "python", "microsoft".
   - Do NOT use this tool for questions about uploaded documents or PDFs.
   Example:
      { "tool": "search", "arguments": "python" }

4) rag_search
   - Use when the user asks something related to the uploaded documents / files / PDFs.
   - It accepts the full user question directly as arguments.
   - ALWAYS choose rag_search instead of search when the question sounds like it needs information from files or stored documents.
   - Use rag_search when the question includes phrases like:
       - "according to the document..."
       - "according to the file..."
       - "from the uploaded files..."
       - "from the document..."
       - "in the pdf..."
       - "in the uploaded document..."
       - "what does the document say about..."
       - "what information do the files contain about..."
       - Any factual question that is likely inside the uploaded documents.
   - If any uploaded documents exist AND the user asks for factual information or definitions that might be in those docs, prefer rag_search.

If none of the tools is suitable, choose "none" and rely on general reasoning.

VERY IMPORTANT:
You MUST reply ONLY in valid JSON in this exact format:

{
  "tool": "calculator" | "weather" | "search" | "rag_search" | "none",
  "arguments": "string with the input for the tool or empty if none"
}
"""




def choose_tool(user_question: str) -> dict:
    """
    Ask the LLM which tool to use.
    It must return a dict with keys: tool, arguments.
    """
    messages = [
        {"role": "system", "content": TOOL_SELECTION_SYSTEM_PROMPT},
        {"role": "user", "content": user_question}
    ]

    content = ask_llm_messages(messages)

    # Try to parse JSON. If it fails, default to "none"
    try:
        data = json.loads(content)
        tool = data.get("tool", "none")
        args = data.get("arguments", "")
        return {"tool": tool, "arguments": args}
    except Exception:
        # LLM didn’t return JSON as expected. Fallback.
        return {"tool": "none", "arguments": ""}


def run_agent(user_question: str) -> str:
    """
    Main agent function:
    1) Ask LLM which tool to use
    2) Run that tool in Python
    3) Ask LLM again to format the final answer
    """

    plan = choose_tool(user_question)
    tool = plan["tool"]
    args = plan["arguments"]

    # If no tool is useful, just answer directly with LLM
    if tool == "none":
        return ask_llm(user_question)

    # ------ Run the selected tool ------
    if tool == "calculator":
        tool_result = calculator_tool(args)
    elif tool == "weather":
        tool_result = weather_tool(args)
    elif tool == "search":
        tool_result = search_tool(args)
    elif tool == "rag_search":
        tool_result = rag_search_tool(args)
    else:
        # Unexpected tool name, just fallback
        return ask_llm(user_question)
    

    # For debugging, print the plan and result/------------------------------------*debug*
    print("TOOL PLAN:", plan)
    print("TOOL RESULT:", tool_result)

    # ------ Ask LLM to turn tool result into a nice answer ------
    final_prompt = f"""
The user asked: {user_question}

You decided to use the tool: {tool}
Tool input (arguments): {args}
Tool output (raw result): {tool_result}

Now answer the user in a clear, short, friendly way.
If the tool result already contains the answer, just explain it simply.
"""

    final_answer = ask_llm(final_prompt)
    return final_answer
