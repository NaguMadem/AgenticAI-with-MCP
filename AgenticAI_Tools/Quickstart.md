# ⚡ Quick Start Guide - 5 Minutes to Real-time Weather!

## 🎯 What You'll Get

A working MCP demo with **REAL-TIME weather data** from OpenWeatherMap API.

---

## 🚀 5-Minute Setup

### 1. Get Free API Key (2 minutes)

```
1. Go to: https://openweathermap.org/api
2. Click "Sign Up" → Create account → Verify email
3. Login → Go to: https://home.openweathermap.org/api_keys
4. Copy your API key (looks like: abc123def456...)
5. Wait 10-120 mins for activation (check email)
```

### 2. Setup Project (2 minutes)

```bash
# Navigate to project directory
cd mcp-realtime-demo

# Create .env file
echo "OPENWEATHER_API_KEY=your_api_key_here" > .env

# Install dependencies
pip install -r requirements.txt
```

### 3. Run! (1 minute)

```bash
streamlit run app.py
```

Browser opens automatically at `http://localhost:8501`

---

## 🧪 Test It

Type in the chat:

```
What's the weather in London?
```

You should see REAL-TIME data:

```
🌤️ Weather in London, GB
🌡️ Temperature: 12.5°C
🤔 Feels like: 11.2°C
☁️ Condition: Broken Clouds
💧 Humidity: 76%
💨 Wind Speed: 4.1 m/s
```

---

## 🎯 More Test Queries

```
✅ "Show me weather in Tokyo"
✅ "What's the temperature in New York?"
✅ "Calculate 15 * 20 + 30"
✅ "Show me all electronics products"
✅ "What products cost less than $50?"
```

---

## ❌ Troubleshooting

**Problem:** "API key not configured"
- **Fix:** Check `.env` file exists and has: `OPENWEATHER_API_KEY=your_key`

**Problem:** "Invalid API key"
- **Fix:** Wait 10-120 minutes after creating key

**Problem:** Can't find city
- **Fix:** Try major cities: London, Tokyo, Paris, New York

---

## 📂 File Checklist

Your project should have:

```
mcp-realtime-demo/
├── app.py                ✅
├── mcp_client.py         ✅
├── config.py             ✅
├── utils.py              ✅
├── requirements.txt      ✅
├── .env                  ✅ (YOU CREATE THIS)
├── .env.example          ✅
├── README.md             ✅
├── SETUP_GUIDE.md        ✅
├── QUICKSTART.md         ✅
└── tools/
    ├── __init__.py       ✅
    ├── weather_tool.py   ✅
    ├── calculator_tool.py ✅
    └── database_tool.py  ✅
```

---

## 🎉 Success Indicators

- ✅ Sidebar shows "✅ Weather API configured"
- ✅ Weather queries return real data
- ✅ Temperature matches actual weather
- ✅ City name and country code appear
- ✅ "Feels like" temperature shown

---

## 🔥 Pro Tips

1. **Test Multiple Cities:** Try different locations to see real variations
2. **Check Update Frequency:** Free tier updates every 10 minutes
3. **Monitor Rate Limits:** You get 60 calls/minute (more than enough!)
4. **Explore Other Tools:** Try calculator and database queries too

---

## 📱 Example Session

```
You: Hi!
Bot: Hello! I'm an MCP-powered assistant...

You: What's the weather in Mumbai?
Bot: Let me check the weather in Mumbai for you.

     🌤️ Weather in Mumbai, IN
     🌡️ Temperature: 28.5°C
     🤔 Feels like: 32.1°C
     ☁️ Condition: Haze
     💧 Humidity: 79%
     💨 Wind Speed: 2.1 m/s

You: Calculate sqrt(144)
Bot: Let me calculate that for you.
     Result: sqrt(144) = 12.0

You: Show me electronics under $100
Bot: Let me search the product database for you.
     Found 2 product(s):
     • Wireless Mouse (Electronics)...
```

---

## 🎓 What's Happening Behind the Scenes?

```
User Query → MCP Client → Detects "weather" intent
    ↓
Calls OpenWeatherMap API with city name
    ↓
Gets real-time data (temp, humidity, wind, etc.)
    ↓
Formats response with emojis
    ↓
Displays to user with tool execution log
```

---

## 🌟 Next Steps

1. ✅ Got it working? Great!
2. 📖 Read full SETUP_GUIDE.md for details
3. 🔧 Try adding your own tools
4. 🎨 Customize the UI
5. 🚀 Deploy to Streamlit Cloud

---

## 🆘 Still Stuck?

1. Check `.env` file format (no quotes, no spaces)
2. Verify API key from OpenWeatherMap dashboard
3. Wait if key was just created (activation time)
4. Try in incognito/private browser window
5. Check terminal for error messages

---

**Ready? Let's go! 🚀**

```bash
streamlit run app.py
```