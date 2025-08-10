import streamlit as st
import asyncio
import sys
import os
from datetime import datetime

# Add the current directory to the Python path
sys.path.append(os.path.dirname(__file__))

# Import the MCP client components
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="MCP Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

class MCPAssistant:
    def __init__(self):
        self.client = None
        self.agent = None
        self.tools = []
    
    async def initialize(self):
        """Initialize the MCP client and agent"""
        try:
            # Check if GROQ_API_KEY is available
            groq_api_key = os.getenv("GROQ_API_KEY")
            if not groq_api_key:
                raise ValueError("GROQ_API_KEY environment variable is not set")
            
            os.environ["GROQ_API_KEY"] = groq_api_key
            
            # Initialize MCP client
            self.client = MultiServerMCPClient(
                {"math": {"command": "python",
                         "args": ["mathserver.py"],
                         "transport": "stdio"},
                 "weather": {"command": "python",
                           "args": ["weather.py"],
                           "transport": "stdio"}}
            )
            
            # Get tools from connected servers
            self.tools = await self.client.get_tools()
            
            # Initialize model and agent
            model = ChatGroq(model="llama-3.1-8b-instant")
            self.agent = create_react_agent(model, self.tools)
            
            return True
        except Exception as e:
            st.error(f"Failed to initialize MCP Assistant: {e}")
            return False
    
    async def query(self, user_input):
        """Send a query to the MCP agent"""
        try:
            config = {"recursion_limit": 50}
            response = await self.agent.ainvoke(
                {"messages": [{"role": "user", "content": user_input}]},
                config=config
            )
            
            if 'messages' in response and response['messages']:
                final_message = response['messages'][-1]
                return final_message.content
            else:
                return "No response received."
        except Exception as e:
            return f"Error: {str(e)}"
    
    async def call_tool_directly(self, tool_name, **kwargs):
        """Call a specific tool directly"""
        try:
            tool = next((t for t in self.tools if t.name == tool_name), None)
            if tool:
                result = await tool.ainvoke(kwargs)
                return result
            else:
                return f"Tool '{tool_name}' not found"
        except Exception as e:
            return f"Error calling tool: {str(e)}"

# Initialize session state
if 'mcp_assistant' not in st.session_state:
    st.session_state.mcp_assistant = None
    st.session_state.initialized = False

def run_async(coro):
    """Helper function to run async code in Streamlit"""
    try:
        loop = asyncio.get_event_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
    
    return loop.run_until_complete(coro)

# Main UI
st.title("🤖 MCP Assistant")
st.markdown("### Math & Weather Assistant powered by Model Context Protocol")

# Sidebar
with st.sidebar:
    st.header("🔧 Connection Status")
    
    if st.button("🔄 Initialize MCP Servers"):
        with st.spinner("Initializing MCP servers..."):
            assistant = MCPAssistant()
            success = run_async(assistant.initialize())
            
            if success:
                st.session_state.mcp_assistant = assistant
                st.session_state.initialized = True
                st.success("✅ MCP servers connected!")
                st.write(f"**Available tools:** {[tool.name for tool in assistant.tools]}")
            else:
                st.error("❌ Failed to connect to MCP servers")
    
    if st.session_state.initialized:
        st.success("🟢 Connected")
        st.write("**Available Tools:**")
        if st.session_state.mcp_assistant:
            for tool in st.session_state.mcp_assistant.tools:
                st.write(f"• {tool.name}")
    else:
        st.warning("🟡 Not connected")
        st.info("Click 'Initialize MCP Servers' to connect")

# Main content area
if st.session_state.initialized and st.session_state.mcp_assistant:
    
    # Create tabs for different functionalities
    tab1, tab2, tab3 = st.tabs(["💬 Chat Assistant", "🧮 Math Calculator", "🌤️ Weather Lookup"])
    
    with tab1:
        st.header("Chat with MCP Assistant")
        st.markdown("Ask me anything about math calculations or weather information!")
        
        # Chat interface
        if 'chat_history' not in st.session_state:
            st.session_state.chat_history = []
        
        # Display chat history
        for message in st.session_state.chat_history:
            with st.chat_message(message["role"]):
                st.write(message["content"])
        
        # Chat input
        if prompt := st.chat_input("Ask me about math or weather..."):
            # Add user message to chat history
            st.session_state.chat_history.append({"role": "user", "content": prompt})
            
            with st.chat_message("user"):
                st.write(prompt)
            
            # Get assistant response
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = run_async(st.session_state.mcp_assistant.query(prompt))
                    st.write(response)
                    
                    # Add assistant response to chat history
                    st.session_state.chat_history.append({"role": "assistant", "content": response})
    
    with tab2:
        st.header("🧮 Math Calculator")
        st.markdown("Perform calculations using the MCP math server")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Basic Operations")
            
            # Addition
            st.write("**Addition**")
            add_a = st.number_input("First number", key="add_a", value=0.0)
            add_b = st.number_input("Second number", key="add_b", value=0.0)
            if st.button("Add", key="add_btn"):
                result = run_async(st.session_state.mcp_assistant.call_tool_directly("add", a=add_a, b=add_b))
                st.success(f"Result: {add_a} + {add_b} = {result}")
            
            # Subtraction
            st.write("**Subtraction**")
            sub_a = st.number_input("First number", key="sub_a", value=0.0)
            sub_b = st.number_input("Second number", key="sub_b", value=0.0)
            if st.button("Subtract", key="sub_btn"):
                result = run_async(st.session_state.mcp_assistant.call_tool_directly("subtract", a=sub_a, b=sub_b))
                st.success(f"Result: {sub_a} - {sub_b} = {result}")
        
        with col2:
            # Multiplication
            st.write("**Multiplication**")
            mul_a = st.number_input("First number", key="mul_a", value=0.0)
            mul_b = st.number_input("Second number", key="mul_b", value=0.0)
            if st.button("Multiply", key="mul_btn"):
                result = run_async(st.session_state.mcp_assistant.call_tool_directly("multiply", a=mul_a, b=mul_b))
                st.success(f"Result: {mul_a} × {mul_b} = {result}")
            
            # Division
            st.write("**Division**")
            div_a = st.number_input("First number", key="div_a", value=0.0)
            div_b = st.number_input("Second number", key="div_b", value=1.0)
            if st.button("Divide", key="div_btn"):
                if div_b != 0:
                    result = run_async(st.session_state.mcp_assistant.call_tool_directly("divide", a=div_a, b=div_b))
                    st.success(f"Result: {div_a} ÷ {div_b} = {result}")
                else:
                    st.error("Cannot divide by zero!")
    
    with tab3:
        st.header("🌤️ Weather Lookup")
        st.markdown("Get weather information for different cities")
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.subheader("Quick City Lookup")
            popular_cities = [
                "London", "Paris", "Tokyo", "New York", "Sydney",
                "Mumbai", "Delhi", "Bangalore", "Berlin", "Amsterdam",
                "Madrid", "Rome"
            ]
            
            selected_city = st.selectbox("Select a city:", popular_cities)
            
            if st.button("Get Weather", key="quick_weather"):
                result = run_async(st.session_state.mcp_assistant.call_tool_directly("get_current_weather", location=selected_city))
                st.info(result)
        
        with col2:
            st.subheader("Custom City Search")
            custom_city = st.text_input("Enter any city name:")
            
            if st.button("Search Weather", key="custom_weather") and custom_city:
                result = run_async(st.session_state.mcp_assistant.call_tool_directly("get_current_weather", location=custom_city))
                st.info(result)
            
            st.markdown("**Available cities with detailed data:**")
            st.write("London, Paris, Tokyo, New York, Sydney, Mumbai, Delhi, Bangalore, Berlin, Amsterdam, Madrid, Rome")
            st.write("*Other cities will show default weather data*")

else:
    # Welcome screen
    st.markdown("""
    ## Welcome to MCP Assistant! 👋
    
    This application demonstrates the **Model Context Protocol (MCP)** in action with:
    
    ### 🧮 Math Server
    - Addition, Subtraction, Multiplication, Division
    - Supports both integers and floating-point numbers
    - Error handling for edge cases (like division by zero)
    
    ### 🌤️ Weather Server  
    - Weather information for major cities worldwide
    - Simulated data for demonstration purposes
    - Supports 12+ popular cities with custom fallback
    
    ### 🤖 AI Agent Integration
    - Powered by Groq's Llama model
    - Natural language interface to MCP tools
    - Smart tool selection based on user queries
    
    ---
    
    **To get started:**
    1. Make sure your `.env` file contains your `GROQ_API_KEY`
    2. Click "Initialize MCP Servers" in the sidebar
    3. Start chatting or use the dedicated tabs for specific functions!
    """)
    
    # Show example queries
    with st.expander("💡 Example Queries"):
        st.markdown("""
        **Math Examples:**
        - "What is 15 + 25?"
        - "Calculate 144 divided by 12"
        - "What's 7 times 8?"
        
        **Weather Examples:**
        - "What's the weather in Tokyo?"
        - "How's the weather in Paris?"
        - "Tell me about London's weather"
        
        **Combined Examples:**
        - "If the temperature in Tokyo is 28°C and in London is 18°C, what's the difference?"
        """)

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using **Model Context Protocol (MCP)**, **Streamlit**, and **Groq**")
