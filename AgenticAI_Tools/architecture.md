# 🏗️ MCP Architecture & Real-time Data Flow

## 📊 System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         USER                                 │
│                    (Web Browser)                             │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│                   STREAMLIT UI                               │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │  Chat    │  │ Sidebar  │  │  Logs    │  │  Stats   │   │
│  │Interface │  │  Tools   │  │ Viewer   │  │  Panel   │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│                     MCP CLIENT                               │
│  • Message Routing                                           │
│  • Intent Detection                                          │
│  • Tool Selection                                            │
│  • Response Formatting                                       │
└───────────────────────┬─────────────────────────────────────┘
                        │
        ┌───────────────┼───────────────┐
        ▼               ▼               ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│ WEATHER TOOL │ │CALCULATOR TOOL│ │DATABASE TOOL │
│              │ │               │ │              │
│ • API Call   │ │ • Expression  │ │ • SQL Query  │
│ • Parse Data │ │   Evaluation  │ │ • Result Set │
│ • Format     │ │ • Safe Math   │ │ • Formatting │
└──────┬───────┘ └───────────────┘ └──────┬───────┘
       │                                   │
       ▼                                   ▼
┌──────────────┐                   ┌──────────────┐
│ OpenWeather  │                   │   SQLite     │
│     API      │                   │   Database   │
│  (External)  │                   │   (Local)    │
└──────────────┘                   └──────────────┘
```

---

## 🔄 Real-time Weather Data Flow

### Step-by-Step Process:

```
1. USER INPUT
   │
   └─> "What's the weather in London?"
   
2. STREAMLIT UI
   │
   ├─> Captures user message
   ├─> Adds to chat history
   └─> Sends to MCP Client
   
3. MCP CLIENT
   │
   ├─> Analyzes message: "weather" keyword detected
   ├─> Extracts parameters: city="London"
   └─> Routes to Weather Tool
   
4. WEATHER TOOL
   │
   ├─> Loads API key from environment
   ├─> Constructs API request
   └─> Calls OpenWeatherMap API
   
5. OPENWEATHERMAP API (External)
   │
   ├─> Receives request
   ├─> Validates API key
   ├─> Fetches current weather data
   └─> Returns JSON response
   
6. WEATHER TOOL (Response Processing)
   │
   ├─> Parses JSON data
   ├─> Extracts: temp, humidity, wind, condition
   ├─> Formats with emojis
   └─> Returns formatted response
   
7. MCP CLIENT
   │
   ├─> Receives tool result
   ├─> Logs tool execution
   └─> Prepares final response
   
8. STREAMLIT UI
   │
   ├─> Displays assistant response
   ├─> Shows tool execution details
   └─> Updates conversation history
   
9. USER
   │
   └─> Sees real-time weather data! 🎉
```

---

## 🌐 OpenWeatherMap API Integration

### API Request Format:

```http
GET http://api.openweathermap.org/data/2.5/weather
    ?q=London
    &appid=YOUR_API_KEY
    &units=metric
```

### API Response (Simplified):

```json
{
  "name": "London",
  "sys": {"country": "GB"},
  "main": {
    "temp": 12.5,
    "feels_like": 11.2,
    "humidity": 76
  },
  "weather": [
    {
      "main": "Clouds",
      "description": "broken clouds"
    }
  ],
  "wind": {"speed": 4.1}
}
```

### Our Processing:

```python
# Extract relevant data
city = data["name"]              # "London"
country = data["sys"]["country"] # "GB"
temp = data["main"]["temp"]      # 12.5
humidity = data["main"]["humidity"] # 76
condition = data["weather"][0]["description"] # "broken clouds"

# Format for display
formatted = f"""
🌤️ Weather in {city}, {country}
🌡️ Temperature: {temp}°C
💧 Humidity: {humidity}%
☁️ Condition: {condition}
"""
```

---

## 🔧 Tool Architecture

### Tool Interface Pattern:

```python
def tool_function(parameters) -> Dict[str, Any]:
    """
    Standard tool interface.
    
    Returns:
        {
            "success": bool,
            "result": Any,
            "error": Optional[str]
        }
    """
    try:
        # 1. Validate inputs
        # 2. Execute operation
        # 3. Return result
        return {"success": True, "result": data, "error": None}
    except Exception as e:
        return {"success": False, "result": None, "error": str(e)}
```

### Tool Registration:

```python
# config.py
TOOLS = [
    {
        "name": "get_weather",
        "description": "Get current weather",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {"type": "string"},
                "units": {"type": "string", "enum": ["celsius", "fahrenheit"]}
            },
            "required": ["city"]
        }
    }
]
```

---

## 🎯 MCP Client Logic Flow

```python
class MCPClient:
    def send_message(self, message):
        # 1. Add to conversation history
        self.history.append({"role": "user", "content": message})
        
        # 2. Detect intent
        if "weather" in message.lower():
            tool = "get_weather"
            params = self.extract_params(message)
        
        # 3. Execute tool
        result = self.execute_tool(tool, params)
        
        # 4. Format response
        response = self.format_response(result)
        
        # 5. Add to history
        self.history.append({"role": "assistant", "content": response})
        
        return response
```

---

## 🔐 Security Architecture

### API Key Protection:

```
.env file (local, not in git)
    ↓
os.getenv() loads at runtime
    ↓
Used only in tool execution
    ↓
Never logged or displayed
```

### Safe Execution:

```python
# Calculator Tool - No eval() vulnerabilities
safe_dict = {
    "sqrt": math.sqrt,
    "sin": math.sin,
    # Only safe functions
}
result = eval(expression, {"__builtins__": {}}, safe_dict)

# Database Tool - Parameterized queries
cursor.execute("SELECT * FROM products WHERE price < ?", (price,))
```

---

## 📦 Data Flow Patterns

### 1. Real-time External Data (Weather)

```
User → MCP → Tool → External API → Tool → MCP → User
         ↓                            ↓
    Intent Detection            Data Transformation
```

### 2. Local Computation (Calculator)

```
User → MCP → Tool → Math Library → Tool → MCP → User
         ↓                            ↓
    Expression Parse              Result Format
```

### 3. Local Storage (Database)

```
User → MCP → Tool → SQLite → Tool → MCP → User
         ↓                      ↓
    Query Parse            Result Format
```

---

## 🚀 Scalability Considerations

### Current (Demo):
- Single instance
- Synchronous execution
- In-memory state
- Local database

### Production Evolution:
```
┌─────────────────┐
│  Load Balancer  │
└────────┬────────┘
         │
    ┌────┴────┬────────────┐
    ▼         ▼            ▼
┌──────┐  ┌──────┐    ┌──────┐
│MCP 1 │  │MCP 2 │    │MCP 3 │
└──┬───┘  └──┬───┘    └──┬───┘
   │         │            │
   └─────────┴────────────┘
             │
    ┌────────┴────────┐
    ▼                 ▼
┌─────────┐    ┌───────────┐
│  Redis  │    │ PostgreSQL│
│ (Cache) │    │   (Data)  │
└─────────┘    └───────────┘
```

---

## 💡 Extension Points

### Adding New Tools:

```
1. Create tool file: tools/new_tool.py
2. Define function with standard interface
3. Add to TOOLS in config.py
4. Register in MCP Client execute_tool()
5. Update UI with tool info
```

### Adding New APIs:

```
1. Get API credentials
2. Add to .env file
3. Update tool to use API
4. Handle rate limits
5. Add error handling
```

---

## 🎓 Key Design Principles

1. **Separation of Concerns**
   - UI layer (Streamlit)
   - Logic layer (MCP Client)
   - Data layer (Tools)

2. **Modularity**
   - Each tool is independent
   - Easy to add/remove tools
   - Clear interfaces

3. **Security First**
   - Environment variables for secrets
   - Safe expression evaluation
   - Parameterized queries

4. **User Experience**
   - Real-time feedback
   - Clear error messages
   - Tool execution transparency

---

## 📊 Performance Metrics

| Operation | Typical Time |
|-----------|--------------|
| Weather API call | 200-500ms |
| Database query | 1-10ms |
| Calculation | <1ms |
| UI render | 50-100ms |
| **Total response** | **250-610ms** |

---

**This architecture enables real-time, secure, and extensible AI interactions! 🚀**