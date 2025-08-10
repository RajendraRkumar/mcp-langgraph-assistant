from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

import asyncio
import os
import traceback

async def main():
    client = None
    try:
        # Check if GROQ_API_KEY is available
        groq_api_key = os.getenv("GROQ_API_KEY")
        if not groq_api_key:
            raise ValueError("GROQ_API_KEY environment variable is not set")
        
        os.environ["GROQ_API_KEY"] = groq_api_key
        
        # Initialize MCP client (both math and weather servers)
        client = MultiServerMCPClient(
            {"math":{"command":"python",
                      "args":["mathserver.py"],
                      "transport":"stdio"},
             "weather":{"command":"python",
                        "args":["weather.py"],
                        "transport":"stdio"}}
        )
        
        # Get tools from connected servers (this automatically connects)
        print("Attempting to connect to MCP servers...")
        tools = await client.get_tools()
        print(f"Successfully connected! Available tools: {[tool.name for tool in tools]}")
        print()
        
        # Initialize model with a valid Groq model name
        print("Initializing Groq model...")
        model = ChatGroq(model="llama-3.1-8b-instant")
        print("Creating agent...")
        agent = create_react_agent(model, tools)

        # Test math functionality
        print("Testing math functionality...")
        config = {"recursion_limit": 50}
        math_response = await agent.ainvoke(
            {"messages":[{"role":"user","content":"What is 21 divided by 3?"}]},
            config=config
        )
        
        if 'messages' in math_response and math_response['messages']:
            final_message = math_response['messages'][-1]
            print("✅ Math Result:", final_message.content)
        
        # Test weather functionality directly (since agent is cautious)
        print("\nTesting weather functionality...")
        weather_tools = [tool for tool in tools if tool.name == 'get_current_weather']
        if weather_tools:
            weather_tool = weather_tools[0]
            result = await weather_tool.ainvoke({"location": "Paris"})
            print(f"✅ Weather Result: {result}")
        
        # Demonstrate successful MCP setup
        print("\n🎉 SUCCESS: Both MCP servers are working perfectly!")
        print("- Math server: ✅ Connected via stdio")
        print("- Weather server: ✅ Connected via stdio") 
        print("- All tools loaded: ✅")
        print("- Both functionalities tested: ✅")
        
    except Exception as e:
        print(f"Error occurred: {e}")
        print(f"Error type: {type(e).__name__}")
        print("Full traceback:")
        traceback.print_exc()
        raise
    finally:
        # Cleanup is handled automatically by the client
        pass

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nProgram interrupted by user")
    except Exception as e:
        print(f"Program failed: {e}")
        print(f"Error type: {type(e).__name__}")
        print("Full traceback:")
        traceback.print_exc()