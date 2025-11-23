def weather_tool(city: str) -> str:
    """
    Returns mock weather information.
    """
    city = city.title()
    return f"Weather in {city}: 28°C, Clear Sky (Mock Data)"
