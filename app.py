import os
import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

# 🔐 Set your Groq API Key (Better: use .env in production)
os.environ["GROQ_API_KEY"] = ""

# Initialize Groq Model
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.7
)

# Create Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful movie assistant."),
    ("human", "{input}")
])

chain = prompt | llm

# Streamlit UI
st.set_page_config(page_title="Movie Assistant", page_icon="🎬")
st.title("🎬 AI Movie Assistant")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# Chat input
if user_input := st.chat_input("Ask about movies..."):
    
    # Save user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    st.chat_message("user").write(user_input)

    # Get AI response
    response = chain.invoke({"input": user_input})
    answer = response.content

    # Save AI response
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
    st.chat_message("assistant").write(answer)
