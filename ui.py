import streamlit as st


PAGE_TITLE = "AI Chatbot"
PAGE_ICON = "💬"


def configure_page() -> None:
    """Configure Streamlit page metadata."""
    st.set_page_config(
        page_title=PAGE_TITLE,
        page_icon=PAGE_ICON,
        layout="wide"
    )


def inject_global_styles() -> None:
    """Inject Copilot-inspired dark theme styles."""
    st.markdown(
        """
        <style>
            :root {
                color-scheme: dark;
            }

            body, [data-testid="stAppViewContainer"], .main, .stApp {
                background: radial-gradient(circle at top left, #13243b, #0b1423 55%, #070b15 100%);
                color: #f4f6fb;
            }

            [data-testid="stSidebar"] {
                background: linear-gradient(180deg, rgba(21,32,53,0.95), rgba(11,19,35,0.98));
                border-right: 1px solid rgba(94,106,136,0.25);
                box-shadow: 1px 0 12px rgba(6,10,19,0.6);
            }

            [data-testid="stSidebar"] * {
                color: #dbe9ff !important;
            }

            [data-testid="stSidebar"] h1,
            [data-testid="stSidebar"] h2,
            [data-testid="stSidebar"] h3 {
                color: #f7faff !important;
            }

            .stTitle {
                color: #f7faff !important;
            }

            h1.copilot-title {
                font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
                font-weight: 600;
                font-size: 2.2rem;
                letter-spacing: 0.01em;
                margin-bottom: 0.25rem;
                color: #f7faff;
            }

            p.copilot-subheader {
                color: rgba(215,225,245,0.82);
                font-size: 1.05rem;
                margin-bottom: 1.8rem;
                font-weight: 400;
            }

            .glass-surface {
                background: rgba(15,24,40,0.55);
                border: 1px solid rgba(88,110,146,0.28);
                border-radius: 18px;
                padding: 1.25rem 1.5rem;
                backdrop-filter: blur(16px);
                box-shadow: 0 14px 32px rgba(5,12,24,0.55);
            }

            .chat-container {
                margin-bottom: 1rem;
                display: flex;
                flex-direction: column;
                gap: 0.75rem;
            }

            .stChatMessage {
                border-radius: 14px;
                padding: 1rem 1.15rem;
                background: rgba(18,29,48,0.65);
                border: 1px solid rgba(64,83,118,0.28);
                box-shadow: inset 0 1px 0 rgba(255,255,255,0.04);
            }

            .stChatMessage[data-testid*="user"] {
                background: linear-gradient(135deg, rgba(42,91,204,0.72), rgba(64,106,218,0.55));
                border: 1px solid rgba(86,130,255,0.4);
            }

            .stChatMessage[data-testid*="assistant"] {
                background: rgba(17,26,43,0.78);
                border: 1px solid rgba(70,90,130,0.36);
            }

            .stChatMessage p {
                color: #f8faff;
                font-size: 1rem;
                line-height: 1.68;
            }

            .stChatMessage li,
            .stChatMessage span,
            .stChatMessage strong,
            .stChatMessage em,
            .stChatMessage code {
                color: #f8faff;
            }

            .stChatMessage li::marker {
                color: rgba(178,198,255,0.96);
            }

            .stChatMessage pre,
            .stChatMessage code,
            .stChatMessage pre code {
                background: rgba(12,24,41,0.9) !important;
                color: #f6f9ff !important;
                border-radius: 12px;
                border: 1px solid rgba(92,120,176,0.45);
                padding: 0.65rem 0.8rem;
                box-shadow: inset 0 1px 0 rgba(255,255,255,0.08);
            }

            .stChatMessage pre code {
                padding: 0;
                border: none;
                box-shadow: none;
            }

            .stChatMessage a {
                color: #86a9ff;
                text-decoration: underline;
            }

            [data-testid="stChatInput"] textarea {
                background: rgba(14,24,40,0.7);
                border: 1px solid rgba(74,96,140,0.35);
                border-radius: 14px;
                color: #f4f7ff;
                font-size: 1rem;
                padding: 0.95rem 1.1rem;
            }

            [data-testid="stChatInput"] textarea::placeholder {
                color: rgba(202,216,252,0.85);
            }

            [data-testid="stChatInput"] > div:first-child {
                background: rgba(11,21,36,0.92);
                border-radius: 16px;
                border: 1px solid rgba(74,96,140,0.35);
                box-shadow: 0 12px 28px rgba(6,12,24,0.55);
            }

            [data-testid="stChatInput"] textarea:focus {
                border-color: rgba(106,140,255,0.68);
                box-shadow: 0 0 0 3px rgba(86,124,255,0.18);
            }

            .stButton>button {
                background: linear-gradient(135deg, #3a66f9, #5a7dff);
                color: #f8fbff;
                border: none;
                border-radius: 12px;
                padding: 0.55rem 1.25rem;
                font-weight: 500;
                box-shadow: 0 10px 20px rgba(44,80,200,0.35);
                transition: all 0.2s ease;
            }

            .stButton>button:hover {
                transform: translateY(-1px);
                box-shadow: 0 14px 28px rgba(44,80,200,0.4);
            }

            .stButton>button:focus:not(:active) {
                outline: 2px solid rgba(101,138,255,0.65);
                outline-offset: 2px;
            }

            .settings-card {
                background: rgba(16,27,44,0.6);
                border: 1px solid rgba(60,84,126,0.32);
                border-radius: 16px;
                padding: 1rem 1.1rem;
                margin-bottom: 1.1rem;
                box-shadow: inset 0 1px 0 rgba(255,255,255,0.04);
            }

            .settings-card label, .settings-card p {
                color: rgba(224,233,255,0.85) !important;
            }

            textarea {
                background: rgba(13,24,39,0.75) !important;
                border: 1px solid rgba(73,97,138,0.35) !important;
                border-radius: 12px !important;
                color: #f1f4ff !important;
                min-height: 140px;
            }

            .stSlider [role="slider"] {
                background: linear-gradient(135deg, #3d6bfa, #7491ff);
                box-shadow: 0 6px 20px rgba(63,102,222,0.4);
            }

            .stSlider [data-baseweb="slider"] {
                padding: 0 0.75rem;
            }

            .stSlider div[data-testid="stTickBarMin"],
            .stSlider div[data-testid="stTickBarMax"],
            .stSlider label {
                color: rgba(212,224,250,0.8) !important;
            }

            hr.copilot-divider {
                border: none;
                height: 1px;
                background: linear-gradient(90deg, rgba(84,110,160,0), rgba(84,110,160,0.4), rgba(84,110,160,0));
                margin: 1rem 0;
            }

            .sidebar-section-title {
                font-size: 0.95rem;
                text-transform: uppercase;
                letter-spacing: 0.08em;
                color: rgba(189,206,244,0.68);
                margin-top: 1.5rem;
                margin-bottom: 0.6rem;
            }

            .sidebar-description {
                font-size: 0.92rem;
                color: rgba(215,228,255,0.8);
            }

            .badge {
                display: inline-flex;
                align-items: center;
                gap: 0.35rem;
                border-radius: 999px;
                padding: 0.35rem 0.7rem;
                font-size: 0.75rem;
                background: rgba(60,92,180,0.6);
                border: 1px solid rgba(88,122,220,0.45);
                color: rgba(233,240,255,0.85);
            }
        </style>
        """,
        unsafe_allow_html=True
    )


def render_header() -> None:
    """Render the main header area."""
    st.markdown(
        """
        <div class="glass-surface" style="margin-bottom: 1.2rem;">
            <div style="display: flex; align-items: center; gap: 0.85rem;">
                <div class="badge">AI Copilot</div>
            </div>
            <h1 class="copilot-title">AI Chatbot</h1>
            <p class="copilot-subheader">Your always-on assistant for fast, thoughtful responses.</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_chat_container_open() -> None:
    """Open the chat container wrapper."""
    st.markdown('<div class="glass-surface chat-container">', unsafe_allow_html=True)


def render_chat_container_close() -> None:
    """Close the chat container wrapper."""
    st.markdown('</div>', unsafe_allow_html=True)


def render_sidebar_header() -> None:
    """Render sidebar primary header."""
    st.sidebar.markdown(
        """
        <div style="padding: 0.5rem 0 1.25rem;">
            <h2 style="margin-bottom: 0.35rem;">Control Center</h2>
            <p style="color: rgba(212,224,250,0.72); font-size: 0.9rem;">Tune the assistant to match your workflow.</p>
        </div>
        <hr class="copilot-divider" />
        """,
        unsafe_allow_html=True
    )
