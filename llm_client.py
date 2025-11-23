import ollama

# change this to "phi3:mini" if you want to test the smaller model
MODEL_NAME = "llama3.2"

def ask_llm(prompt: str) -> str:
    """
    Send a prompt to the local Ollama model and get the reply text.
    """
    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        # Ollama returns a dict: {'message': {'role': 'assistant', 'content': '...'}, ...}
        return response["message"]["content"]
    except Exception as e:
        # In case something goes wrong, we return the error as text
        return f"[LLM Error] {e}"


def ask_llm(prompt: str) -> str:
    """
    Simple helper: single-message chat.
    """
    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return response["message"]["content"]
    except Exception as e:
        return f"[LLM Error] {e}"


def ask_llm_messages(messages: list[dict]) -> str:
    """
    Advanced helper: you pass a full list of messages 
    (system + user, etc.).
    """
    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=messages
        )
        return response["message"]["content"]
    except Exception as e:
        return f"[LLM Error] {e}"
    

"""We’ll use ask_llm_messages for tool decision,
and ask_llm for normal answers."""