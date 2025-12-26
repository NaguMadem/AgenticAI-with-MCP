import json
from typing import Dict, Any, List
import streamlit as st

def format_message_for_display(role: str, content: str) -> None:
    """Format and display a message in the chat interface."""
    if role == "user":
        st.chat_message("user").write(content)
    elif role == "assistant":
        st.chat_message("assistant").write(content)
    elif role == "tool":
        with st.expander("🔧 Tool Execution Details", expanded=False):
            st.code(content, language="json")

def log_tool_use(tool_name: str, tool_input: Dict[str, Any], tool_result: Any) -> None:
    """Log tool usage for debugging."""
    log_entry = {
        "tool": tool_name,
        "input": tool_input,
        "result": tool_result
    }
    
    if "tool_logs" not in st.session_state:
        st.session_state.tool_logs = []
    
    st.session_state.tool_logs.append(log_entry)

def clear_chat_history() -> None:
    """Clear the chat history."""
    st.session_state.messages = []
    st.session_state.conversation_history = []
    if "tool_logs" in st.session_state:
        st.session_state.tool_logs = []

def export_conversation() -> str:
    """Export conversation history as JSON."""
    export_data = {
        "messages": st.session_state.get("messages", []),
        "tool_logs": st.session_state.get("tool_logs", [])
    }
    return json.dumps(export_data, indent=2)

def get_conversation_stats() -> Dict[str, int]:
    """Get statistics about the current conversation."""
    messages = st.session_state.get("messages", [])
    tool_logs = st.session_state.get("tool_logs", [])
    
    user_messages = sum(1 for m in messages if m["role"] == "user")
    assistant_messages = sum(1 for m in messages if m["role"] == "assistant")
    tool_calls = len(tool_logs)
    
    return {
        "user_messages": user_messages,
        "assistant_messages": assistant_messages,
        "tool_calls": tool_calls,
        "total_messages": len(messages)
    }