import json
from typing import Dict, Any, List, Optional
from tools import (
    get_weather, format_weather_response,
    calculate, format_calculation_response,
    database_query, format_database_response
)
from config import TOOLS, MCP_CONFIG

class MCPClient:
    """
    MCP Client that handles communication with Claude API and tool execution.
    This simulates the MCP protocol flow.
    """
    
    def __init__(self):
        self.tools = TOOLS
        self.conversation_history = []
        
    def execute_tool(self, tool_name: str, tool_input: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a tool and return the result."""
        
        if tool_name == "get_weather":
            result = get_weather(
                city=tool_input.get("city"),
                units=tool_input.get("units", "celsius")
            )
            formatted = format_weather_response(result)
            return {"result": result, "formatted": formatted}
            
        elif tool_name == "calculate":
            result = calculate(expression=tool_input.get("expression"))
            formatted = format_calculation_response(result)
            return {"result": result, "formatted": formatted}
            
        elif tool_name == "database_query":
            result = database_query(query=tool_input.get("query"))
            formatted = format_database_response(result)
            return {"result": result, "formatted": formatted}
            
        else:
            return {
                "result": {"error": f"Unknown tool: {tool_name}"},
                "formatted": f"Error: Tool '{tool_name}' not found"
            }
    
    async def send_message(self, message: str, api_key: Optional[str] = None) -> Dict[str, Any]:
        """
        Send a message to Claude and handle tool use if needed.
        This method simulates the MCP flow with Claude API.
        """
        
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": message
        })
        
        # In a real implementation, this would call the Anthropic API
        # For this demo, we'll simulate Claude's behavior
        
        response = self._simulate_claude_response(message)
        
        return response
    
    def _simulate_claude_response(self, message: str) -> Dict[str, Any]:
        """
        Simulate Claude's response with tool use detection.
        In production, this would be actual API calls.
        """
        
        message_lower = message.lower()
        
        # Detect if tools should be used
        tool_uses = []
        assistant_text = ""
        
        # Check for weather queries
        if any(word in message_lower for word in ["weather", "temperature", "forecast"]):
            # Extract city name (simplified)
            cities = ["london", "new york", "tokyo", "paris", "sydney", "mumbai", "dubai", "moscow", "beijing", "los angeles"]
            city = None
            for c in cities:
                if c in message_lower:
                    city = c
                    break
            
            if city:
                tool_uses.append({
                    "type": "tool_use",
                    "id": "tool_weather_1",
                    "name": "get_weather",
                    "input": {"city": city, "units": "celsius"}
                })
                assistant_text = f"Let me check the weather in {city.title()} for you."
        
        # Check for calculations
        if any(word in message_lower for word in ["calculate", "compute", "what is", "solve"]):
            # Try to extract mathematical expression
            import re
            # Simple pattern matching for numbers and operators
            if re.search(r'\d+\s*[\+\-\*/]\s*\d+', message):
                expr = re.search(r'[\d\+\-\*/\.\(\)\s]+', message)
                if expr:
                    tool_uses.append({
                        "type": "tool_use",
                        "id": "tool_calc_1",
                        "name": "calculate",
                        "input": {"expression": expr.group().strip()}
                    })
                    assistant_text = "Let me calculate that for you."
        
        # Check for database queries
        if any(word in message_lower for word in ["product", "products", "inventory", "stock", "database"]):
            tool_uses.append({
                "type": "tool_use",
                "id": "tool_db_1",
                "name": "database_query",
                "input": {"query": message}
            })
            assistant_text = "Let me search the product database for you."
        
        # Execute tools if any were triggered
        tool_results = []
        final_response = ""
        
        if tool_uses:
            for tool_use in tool_uses:
                result = self.execute_tool(
                    tool_name=tool_use["name"],
                    tool_input=tool_use["input"]
                )
                tool_results.append({
                    "tool_use_id": tool_use["id"],
                    "tool_name": tool_use["name"],
                    "result": result
                })
                final_response += f"\n\n{result['formatted']}"
            
            final_response = assistant_text + final_response
        else:
            # No tools needed, provide direct response
            final_response = self._generate_text_response(message)
        
        # Add assistant response to history
        self.conversation_history.append({
            "role": "assistant",
            "content": final_response
        })
        
        return {
            "content": final_response,
            "tool_uses": tool_uses,
            "tool_results": tool_results,
            "stop_reason": "end_turn"
        }
    
    def _generate_text_response(self, message: str) -> str:
        """Generate a text response when no tools are needed."""
        responses = {
            "hello": "Hello! I'm an MCP-powered assistant. I can help you with weather information, calculations, and product database queries. What would you like to know?",
            "help": "I can assist you with:\n\n1. **Weather**: Ask about weather in major cities (e.g., 'What's the weather in London?')\n2. **Calculations**: Solve math problems (e.g., 'Calculate 25 * 4 + 10')\n3. **Product Database**: Query our product inventory (e.g., 'Show me all electronics' or 'What products cost less than $50?')\n\nJust ask me anything!",
            "thanks": "You're welcome! Feel free to ask if you need anything else.",
        }
        
        message_lower = message.lower()
        
        for key, response in responses.items():
            if key in message_lower:
                return response
        
        return "I'm here to help! You can ask me about weather, calculations, or product information. What would you like to know?"
    
    def get_available_tools(self) -> List[Dict[str, Any]]:
        """Return list of available tools."""
        return self.tools
    
    def clear_history(self):
        """Clear conversation history."""
        self.conversation_history = []