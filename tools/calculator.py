import re

def calculator_tool(expression: str) -> str:
    """
    Evaluate basic arithmetic expressions.
    We first clean the string so if LLM sends:
    'evaluate this (3+3)*3'
    we extract '(3+3)*3'.
    """
    try:
        # keep only numbers, spaces, and math symbols
        cleaned = "".join(re.findall(r"[0-9\.\+\-\*\/\(\)\s]", expression))

        cleaned = cleaned.strip()
        if not cleaned:
            return "Calculator Error: no valid math expression found."

        result = eval(cleaned)
        return str(result)
    except Exception as e:
        return f"Calculator Error: {e}"
