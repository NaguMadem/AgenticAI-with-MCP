import streamlit as st
from agent.agent import SimpleAgent

st.set_page_config(page_title="Simple Agentic AI", layout="centered")

st.title("🤖 Simple Agentic AI Demo")

agent = SimpleAgent()

user_input = st.text_input("Enter a task or question:")

if st.button("Run Agent"):
    if user_input:
        decision, output = agent.run(user_input)

        st.subheader("Agent Decision")
        st.write(decision)

        st.subheader("Agent Output")
        st.write(output)
    else:
        st.warning("Please enter something")
