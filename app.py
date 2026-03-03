from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

# Page configuration
st.set_page_config(
    page_title="Blood Sugar AI Assistant",
    page_icon="🩸",
    layout="wide"
)

# Custom CSS Styling
st.markdown("""
    <style>
        .main {
            background: linear-gradient(to right, #0f2027, #203a43, #2c5364);
        }

        /* User message */
        .user-msg {
            background: linear-gradient(135deg, #1e88e5, #1565c0);
            color: white;
            padding: 15px;
            border-radius: 15px;
            margin-bottom: 10px;
            font-size: 16px;
        }

        /* Bot message FIXED */
        .bot-msg {
            background: #1e1e1e;   /* Dark background */
            color: #ffffff;        /* White text */
            padding: 15px;
            border-radius: 15px;
            margin-bottom: 10px;
            border: 1px solid #333;
            font-size: 16px;
        }

        /* Input box styling */
        .stTextInput > div > div > input {
            background-color: #1e1e1e;
            color: white;
            border-radius: 10px;
            padding: 12px;
            border: 1px solid #444;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background: #111;
        }

        .title {
            text-align: center;
            font-size: 42px;
            font-weight: bold;
            color: #ff5252;
        }
    </style>
""", unsafe_allow_html=True)

# Title Section
st.markdown("<div class='title'>🩸 Blood Sugar AI Assistant</div>", unsafe_allow_html=True)
st.write("### Ask anything related to blood sugar, diabetes, insulin, diet, etc.")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    temperature = st.slider("Model Temperature", 0.0, 1.0, 0.7)
    max_tokens = st.slider("Max Tokens", 50, 500, 200)
    st.info("Adjust creativity and response length.")

# Prompt Template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful medical assistant specialized in blood sugar and diabetes related topics."),
        ("user", "Question: {question}")
    ]
)

# Model
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=temperature,
    max_tokens=max_tokens
)

output_parser = StrOutputParser()
chain = prompt | llm | output_parser

# Session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# User input
question = st.text_input("💬 Enter your question here:")

if question:
    with st.spinner("Thinking... 🤖"):
        response = chain.invoke({"question": question})
        
        # Save messages
        st.session_state.messages.append(("user", question))
        st.session_state.messages.append(("bot", response))

# Display chat history
for role, message in st.session_state.messages:
    if role == "user":
        st.markdown(f"<div class='chat-box user-msg'>👤 {message}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='chat-box bot-msg'>🤖 {message}</div>", unsafe_allow_html=True)

    
 


