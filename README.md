# MCP Assistant - Math & Weather App

A demonstration of **Model Context Protocol (MCP)** with a beautiful Streamlit frontend, featuring math operations and weather lookup capabilities.

## 🌟 Features

### 🧮 Math Server
- Addition, Subtraction, Multiplication, Division
- Supports integers and floating-point numbers
- Robust error handling (division by zero protection)

### 🌤️ Weather Server
- Weather information for 12+ major cities
- Simulated realistic weather data
- Custom fallback for unknown locations

### 🤖 AI Agent Integration
- Natural language interface powered by Groq's Llama model
- Smart tool selection based on user queries
- Conversational chat interface

### 🖥️ Streamlit Frontend
- Beautiful, responsive web interface
- Multiple interaction modes:
  - **Chat Assistant**: Natural language queries
  - **Math Calculator**: Direct tool access with forms
  - **Weather Lookup**: City selection and custom search
- Real-time MCP server connection status

## 🚀 Quick Start

### 1. Environment Setup
```bash
# Copy the environment template
cp .env.example .env

# Add your Groq API key to .env
GROQ_API_KEY=your_groq_api_key_here
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Web App
```bash
# Option 1: Direct command
streamlit run app.py

or

python -m streamlit run app.py

# Option 2: Use the batch file (Windows)
run_app.bat
```

### 4. Access the App
- Open your browser to `http://localhost:8501`
- Click "Initialize MCP Servers" in the sidebar
- Start chatting or use the dedicated tabs!

## 📁 Project Structure

```
My_mcp_projects/
├── 🌐 app.py              # Streamlit frontend
├── 🧮 mathserver.py       # Math MCP server
├── 🌤️ weather.py          # Weather MCP server
├── 🤖 client.py           # Command-line MCP client
├── 📋 requirements.txt    # Python dependencies
├── 🔧 .env.example        # Environment template
├── 🚀 run_app.bat         # Quick start script
└── 📖 README.md           # This file
```

## 🎯 Usage Examples

### Chat Interface
- "What is 15 + 25?"
- "What's the weather in Tokyo?"
- "If the temperature in Paris is 22°C and London is 18°C, what's the difference?"

### Math Calculator
- Direct form inputs for precise calculations
- Support for decimal numbers
- Real-time results

### Weather Lookup
- Quick selection from popular cities
- Custom city search
- Detailed weather information

## 🛠️ Technical Details

### MCP Architecture
- **Transport**: stdio (for both servers)
- **Protocol**: Model Context Protocol
- **Agent**: LangGraph React Agent
- **LLM**: Groq Llama-3.1-8b-instant

### Available Cities
London, Paris, Tokyo, New York, Sydney, Mumbai, Delhi, Bangalore, Berlin, Amsterdam, Madrid, Rome

### Error Handling
- Comprehensive error handling for all MCP operations
- Graceful fallbacks for connection issues
- User-friendly error messages in the UI

## 🔧 Development

### Running Individual Components
```bash
# Test math server
python mathserver.py

# Test weather server  
python weather.py

# Test command-line client
python client.py
```

### Adding New Tools
1. Add functions to `mathserver.py` or `weather.py`
2. Decorate with `@mcp.tool()`
3. The Streamlit app will automatically detect new tools

## 📝 Notes

- This is a demonstration project using simulated weather data
- All calculations are performed by the MCP math server
- The AI agent intelligently selects appropriate tools based on user queries
- No external API costs - everything runs locally

## 🤝 Contributing

Feel free to extend this project by:
- Adding more mathematical operations
- Expanding weather data sources
- Creating additional MCP servers
- Enhancing the UI with more features

---

Built with ❤️ using **Model Context Protocol**, **Streamlit**, **LangGraph**, and **Groq**