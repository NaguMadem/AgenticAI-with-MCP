import os
from typing import Dict, Any

# MCP Configuration
MCP_CONFIG = {
    "model": "claude-sonnet-4-20250514",
    "max_tokens": 1000,
    "temperature": 0.7,
}

# Available Tools Configuration
TOOLS = [
    {
        "name": "get_weather",
        "description": "Get current weather information for a specified city",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The city name to get weather for"
                },
                "units": {
                    "type": "string",
                    "enum": ["celsius", "fahrenheit"],
                    "description": "Temperature units",
                    "default": "celsius"
                }
            },
            "required": ["city"]
        }
    },
    {
        "name": "calculate",
        "description": "Perform mathematical calculations",
        "input_schema": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Mathematical expression to evaluate (e.g., '2 + 2', 'sqrt(16)')"
                }
            },
            "required": ["expression"]
        }
    },
    {
        "name": "database_query",
        "description": "Query a simple SQLite database of products",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Natural language query about products"
                }
            },
            "required": ["query"]
        }
    }
]

# Streamlit Page Configuration
PAGE_CONFIG = {
    "page_title": "MCP Real-time Demo",
    "page_icon": "🤖",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}