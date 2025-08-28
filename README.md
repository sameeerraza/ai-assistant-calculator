# AI Assistant with Calculator

A Python-based AI assistant built with LangChain and LangGraph that can perform calculations and chat with users.

## Features
- Interactive chat interface
- Basic calculator functionality (add, subtract, multiply, divide)
- Calculation result chaining
- Powered by Gemini 2.0 Flash model

## Setup
1. Clone this repository
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file with your API key: GEMINI_API_KEY="your_api_key_here"
4. 4. Run: `python main.py`

## Usage
- Type your message and press Enter
- Use natural language for calculations: "What is 15 + 25?"
- Type 'quit' to exit

## Files
- `main.py` - Main application entry point
- `agent.py` - Agent configuration and setup
- `tools.py` - Calculator tool implementation