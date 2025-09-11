"""
app.py
------
This is the Streamlit web interface for the RAG system.
It:
1. Displays a simple chatbot UI.
2. Sends user questions to rag_agent.ask_question().
3. Shows conversation history.
"""

import streamlit as st                              # Import Streamlit library for UI
from rag_agent import ask_question                  # Import RAG system’s Q&A function

# ---------- PAGE CONFIG ----------
st.set_page_config(                                 # Set Streamlit page settings
    page_title="📚 PDF Chatbot",                    # Title on browser tab
    layout="centered"                               # Center layout
)

st.title("🤖 Chat with your PDFs")                  # Display main page title
st.write("This chatbot uses a RAG system (Retrieval-Augmented Generation) "
         "to answer questions based only on your uploaded PDF documents.")  
# Explain what the app does

# ---------- CHAT HISTORY ----------
if "messages" not in st.session_state:              # If no chat history exists yet
    st.session_state["messages"] = []               # Initialize empty message list

# Display stored messages
for msg in st.session_state["messages"]:            # Loop through history
    with st.chat_message(msg["role"]):              # Open correct message container (user/assistant)
        st.write(msg["content"])                    # Show stored text

# ---------- USER INPUT ----------
if query := st.chat_input("Ask a question about your PDFs..."):   # Display chat input box
    st.session_state["messages"].append(                         # Add user message to history
        {"role": "user", "content": query}
    )

    with st.chat_message("user"):                   # Show user’s message instantly
        st.write(query)

    # Generate assistant’s reply
    with st.chat_message("assistant"):              # Assistant message container
        with st.spinner("Thinking..."):             # Show spinner while processing
            answer = ask_question(query)            # Call RAG pipeline
            st.write(answer)                        # Display assistant’s answer

    # Save assistant message to chat history
    st.session_state["messages"].append(            
        {"role": "assistant", "content": answer}
    )
