from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered",
)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("## 🤖 Generative AI Chatbot")
    st.markdown(
        """
        **Powered by**
        - Groq LLM  
        - LLaMA 3.3 (70B)  
        - LangChain  
        
        ---
        **Features**
        - Fast responses  
        - Context-aware chat  
        - Secure & scalable  
        """
    )
    st.markdown("---")
    st.caption("© 2026 Vinayak K V")

# ---------------- MAIN HEADER ----------------
st.markdown(
    """
    <h1 style="text-align:center;">💬 Generative AI Chatbot</h1>
    <p style="text-align:center; color: gray;">
        Ask questions, get instant AI-powered answers
    </p>
    """,
    unsafe_allow_html=True,
)

# ---------------- SESSION STATE ----------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---------------- DISPLAY CHAT HISTORY ----------------
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- LLM INIT ----------------
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.0,
)

# ---------------- USER INPUT ----------------
user_prompt = st.chat_input("Type your message here...")

if user_prompt:
    # Show user message
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append(
        {"role": "user", "content": user_prompt}
    )

    # LLM call
    response = llm.invoke(
        [
            {"role": "system", "content": "You are a professional, helpful AI assistant."},
            *st.session_state.chat_history
        ]
    )

    assistant_response = response.content

    # Save assistant response
    st.session_state.chat_history.append(
        {"role": "assistant", "content": assistant_response}
    )

    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(assistant_response)

# ---------------- FOOTER ----------------
st.markdown(
    """
    <hr>
    <p style="text-align:center; color: gray; font-size: 0.9em;">
        Built with ❤️ using Streamlit, LangChain & Groq
    </p>
    """,
    unsafe_allow_html=True,
)
