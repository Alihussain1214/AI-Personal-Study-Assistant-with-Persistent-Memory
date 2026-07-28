import streamlit as st
from llm import generate_response
from memory import add_memory, search_memory

st.set_page_config(
    page_title="AI Personal Study Assistant",
    page_icon="📚",
    layout="centered"
)

st.title("📚 AI Personal Study Assistant")
st.caption("Your study companion that remembers your progress.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Ask me anything about your studies...")

if user_input:

    # Display user message
    st.chat_message("user").markdown(user_input)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Retrieve relevant memories
    memories = search_memory(user_input)

    # Generate response
    response = generate_response(user_input, memories)

    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

from memory_handler import process_user_message

process_user_message(user_input)