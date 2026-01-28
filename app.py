import streamlit as st
import os
from dotenv import load_dotenv
from functions import get_gemini_response, map_role
from ui import (
    configure_page,
    inject_global_styles,
    render_header,
    render_chat_container_open,
    render_chat_container_close,
    render_sidebar_header,
)

# Load environment variables
load_dotenv()

# Initialize session state for settings
if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = "You are a helpful, intelligent chatbot that provides informative and concise responses."

if "temperature" not in st.session_state:
    st.session_state.temperature = 0.7

if "sidebar_tab" not in st.session_state:
    st.session_state.sidebar_tab = "About"

configure_page()
inject_global_styles()
render_header()

# Chat container
render_chat_container_open()

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

if "gemini_history" not in st.session_state:
    st.session_state.gemini_history = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

render_chat_container_close()

# Chat input
user_input = st.chat_input("Ask me anything...")

# When user sends a message
if user_input:
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Get response from AI
    with st.spinner("Processing..."):
        response, history = get_gemini_response(
            user_input, 
            st.session_state.gemini_history, 
            system_prompt=st.session_state.system_prompt,
            temperature=st.session_state.temperature
        )
        st.session_state.gemini_history = history
    
    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})
    
    # Force a rerun to update the UI - better user experience
    st.rerun()

# Sidebar with tabs for About and Settings
render_sidebar_header()

with st.sidebar:
    tab_selection = st.radio(
        "Select tab",
        ["About", "Settings"],
        index=0 if st.session_state.sidebar_tab == "About" else 1,
        horizontal=True,
        label_visibility="collapsed"
    )
    st.session_state.sidebar_tab = tab_selection

    st.markdown('<hr class="copilot-divider" />', unsafe_allow_html=True)

    if tab_selection == "About":
        st.markdown(
            """
            <div class="settings-card">
                <h3 style="margin-bottom: 0.6rem;">Professional AI Copilot</h3>
                <p class="sidebar-description">Ask natural questions and receive contextual responses with persistent memory.</p>
            </div>
            <div class="settings-card">
                <h4 class="sidebar-section-title" style="margin-top: 0;">Quick How-To</h4>
                <ol style="padding-left: 1.2rem; color: rgba(224,233,255,0.78); line-height: 1.5;">
                    <li>Type your prompt in the chat box.</li>
                    <li>Hit Enter to send.</li>
                    <li>Review the response and continue the flow.</li>
                </ol>
            </div>
            <div class="settings-card">
                <h4 class="sidebar-section-title" style="margin-top: 0;">Highlights</h4>
                <ul style="padding-left: 1.2rem; color: rgba(224,233,255,0.78); line-height: 1.5;">
                    <li>Conversational memory retention.</li>
                    <li>Balanced, thoughtful answers.</li>
                    <li>Copilot-inspired interface.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            """
            <div class="settings-card">
                <h3 style="margin-bottom: 0.8rem;">Chatbot Settings</h3>
                <p class="sidebar-description">Tune the assistant persona and creativity.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        with st.container():
            st.markdown("<div class=\"sidebar-section-title\">System Prompt</div>", unsafe_allow_html=True)
            st.markdown(
                "<p class=\"sidebar-description\">Guide the assistant personality and tone.</p>",
                unsafe_allow_html=True
            )
            system_prompt = st.text_area(
                "System Prompt",
                value=st.session_state.system_prompt,
                height=160,
                key="system_prompt_input",
                help="This message guides how the AI responds"
            )

        with st.container():
            st.markdown("<div class=\"sidebar-section-title\">Temperature</div>", unsafe_allow_html=True)
            st.markdown(
                "<p class=\"sidebar-description\">Lower values stay focused, higher values explore more ideas.</p>",
                unsafe_allow_html=True
            )
            temperature = st.slider(
                "Temperature",
                min_value=0.0,
                max_value=1.0,
                value=st.session_state.temperature,
                step=0.1,
                key="temperature_input",
                help="Controls randomness: lower is more focused, higher is more creative"
            )

        if st.button("Save Settings"):
            st.session_state.system_prompt = system_prompt
            st.session_state.temperature = temperature
            st.success("Settings saved!")

    st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)

    if st.button("Clear Conversation", key="clear_chat"):
        st.session_state.messages = []
        st.session_state.gemini_history = []
        st.rerun()

    st.markdown(
        "<div style='margin-top: auto; padding-top: 1.5rem; font-size: 0.78rem; color: rgba(204,216,240,0.55);'>Version 1.0.0</div>",
        unsafe_allow_html=True
    )