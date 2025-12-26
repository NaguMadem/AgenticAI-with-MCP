import streamlit as st
import asyncio
import os
from dotenv import load_dotenv
from mcp_client import MCPClient
from config import PAGE_CONFIG, TOOLS
from utils import (
    format_message_for_display,
    log_tool_use,
    clear_chat_history,
    export_conversation,
    get_conversation_stats
)
import json

# Load environment variables from .env file
load_dotenv()

# Page configuration
st.set_page_config(**PAGE_CONFIG)

# Initialize session state
if "mcp_client" not in st.session_state:
    st.session_state.mcp_client = MCPClient()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "tool_logs" not in st.session_state:
    st.session_state.tool_logs = []

# Sidebar
with st.sidebar:
    st.title("🤖 MCP Demo")
    st.markdown("### Model Context Protocol")
    st.markdown("Real-time AI with external tools")
    
    st.divider()
    
    # API Status
    st.markdown("### 🔑 API Status")
    weather_api_key = os.getenv("OPENWEATHER_API_KEY")
    if weather_api_key:
        st.success("✅ Weather API configured")
    else:
        st.error("❌ Weather API not configured")
        st.caption("Set OPENWEATHER_API_KEY in .env file")
    
    st.divider()
    
    # Tool status
    st.markdown("### 🔧 Available Tools")
    for tool in TOOLS:
        st.markdown(f"✅ **{tool['name']}**")
        st.caption(tool['description'])
    
    st.divider()
    
    # Conversation stats
    st.markdown("### 📊 Conversation Stats")
    stats = get_conversation_stats()
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Messages", stats["total_messages"])
        st.metric("User", stats["user_messages"])
    with col2:
        st.metric("Tools Used", stats["tool_calls"])
        st.metric("Assistant", stats["assistant_messages"])
    
    st.divider()
    
    # Actions
    st.markdown("### ⚙️ Actions")
    
    if st.button("🗑️ Clear Chat", use_container_width=True):
        clear_chat_history()
        st.session_state.mcp_client.clear_history()
        st.rerun()
    
    if st.button("💾 Export Chat", use_container_width=True):
        export_data = export_conversation()
        st.download_button(
            label="Download JSON",
            data=export_data,
            file_name="conversation_export.json",
            mime="application/json",
            use_container_width=True
        )
    
    # Tool logs viewer
    if st.session_state.tool_logs:
        with st.expander("🔍 View Tool Logs"):
            for i, log in enumerate(st.session_state.tool_logs):
                st.markdown(f"**Call {i+1}: {log['tool']}**")
                st.json(log)

# Main chat interface
st.title("💬 MCP Real-time Chat Demo")
st.markdown("Chat with an AI assistant powered by Model Context Protocol")

# Display example queries
with st.expander("💡 Example Queries", expanded=False):
    st.markdown("""
    Try asking:
    - "What's the weather in London?"
    - "Calculate 127 * 45 + 89"
    - "Show me all electronics products"
    - "What products cost less than $50?"
    - "List products in the furniture category"
    """)

# Display chat history
for message in st.session_state.messages:
    format_message_for_display(message["role"], message["content"])

# Chat input
if prompt := st.chat_input("Ask me anything..."):
    # Add user message to chat
    st.session_state.messages.append({"role": "user", "content": prompt})
    format_message_for_display("user", prompt)
    
    # Show thinking indicator
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # Get response from MCP client
            response = asyncio.run(st.session_state.mcp_client.send_message(prompt))
            
            # Log tool uses
            if response.get("tool_results"):
                for tool_result in response["tool_results"]:
                    log_tool_use(
                        tool_name=tool_result["tool_name"],
                        tool_input=tool_result.get("input", {}),
                        tool_result=tool_result["result"]
                    )
            
            # Display response
            assistant_message = response["content"]
            st.write(assistant_message)
            
            # Show tool execution details
            if response.get("tool_results"):
                with st.expander("🔧 Tool Execution Details"):
                    for tool_result in response["tool_results"]:
                        st.markdown(f"**Tool:** {tool_result['tool_name']}")
                        st.json(tool_result["result"])
    
    # Add assistant message to chat
    st.session_state.messages.append({
        "role": "assistant",
        "content": assistant_message
    })

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: #666; font-size: 0.9em;'>
    <p>Built with Streamlit | Powered by Model Context Protocol (MCP)</p>
    <p>This demo showcases real-time tool integration using MCP architecture</p>
</div>
""", unsafe_allow_html=True)