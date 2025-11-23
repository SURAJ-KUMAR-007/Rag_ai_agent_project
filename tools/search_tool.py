import json

def search_tool(keyword: str) -> str:
    """
    Search keyword inside a local JSON file.
    """
    try:
        with open("data.json", "r") as f:
            data = json.load(f)

        results = [item for item in data if keyword.lower() in item.lower()]

        if results:
            return "\n".join(results)
        else:
            return "No match found."
    except Exception as e:
        return f"Search Tool Error: {e}"
