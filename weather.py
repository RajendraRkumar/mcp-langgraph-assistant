from mcp.server.fastmcp import FastMCP
import asyncio

mcp = FastMCP("Weather")

@mcp.tool()
async def get_current_weather(location: str) -> str:
    """ summary: Gets the current weather for a given location."""
    try:
        # Validate input
        if not location or not location.strip():
            return "Please provide a valid location name."
        
        location = location.strip()
        location_lower = location.lower()
        
        # Simple hardcoded weather responses
        if location_lower == "tokyo":
            return "Weather at Tokyo is 20 degrees Celsius with clear skies."
        elif location_lower == "london":
            return "Weather at London is 18 degrees Celsius with light rain."
        elif location_lower == "paris":
            return "Weather at Paris is 22 degrees Celsius with partly cloudy skies."
        elif location_lower == "new york":
            return "Weather at New York is 25 degrees Celsius with sunny skies."
        elif location_lower == "sydney":
            return "Weather at Sydney is 26 degrees Celsius with warm sunshine."
        elif location_lower == "mumbai":
            return "Weather at Mumbai is 32 degrees Celsius with hot and humid conditions."
        elif location_lower == "delhi":
            return "Weather at Delhi is 30 degrees Celsius with hazy skies."
        elif location_lower == "bangalore":
            return "Weather at Bangalore is 24 degrees Celsius with pleasant weather."
        elif location_lower == "berlin":
            return "Weather at Berlin is 12 degrees Celsius with cold and windy conditions."
        elif location_lower == "amsterdam":
            return "Weather at Amsterdam is 15 degrees Celsius with light drizzle."
        elif location_lower == "madrid":
            return "Weather at Madrid is 26 degrees Celsius with sunny and warm weather."
        elif location_lower == "rome":
            return "Weather at Rome is 24 degrees Celsius with clear skies."
        else:
            return f"Weather at {location} is 23 degrees Celsius with partly cloudy skies."
        
    except Exception as e:
        return f"Sorry, I couldn't get the weather information for {location}."

if __name__ == "__main__":
    # Run the server with stdio transport (supported by FastMCP)
    mcp.run(transport="stdio")
    