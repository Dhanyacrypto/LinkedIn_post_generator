"""
utils/helpers.py
----------------
Shared helper functions used across all pages.
"""

import json
import re
import streamlit as st
from groq import Groq


# ─────────────────────────────────────────────
# Session helpers
# ─────────────────────────────────────────────

def is_logged_in() -> bool:
    """Return True if a user is stored in session state."""
    return "user" in st.session_state and st.session_state["user"] is not None


def require_login():
    """Redirect to login page if not authenticated."""
    if not is_logged_in():
        st.warning("🔒 Please log in to access this page.")
        st.page_link("pages/login.py", label="Go to Login →")
        st.stop()


def current_user() -> dict:
    """Return the current logged-in user dict."""
    return st.session_state.get("user", {})


def logout():
    """Clear session state to log the user out."""
    st.session_state.clear()


# ─────────────────────────────────────────────
# Groq wrapper
# ─────────────────────────────────────────────

# Default Groq model — fast and free-tier friendly
GROQ_DEFAULT_MODEL = "llama-3.3-70b-versatile"


def get_groq_client() -> Groq:
    """Return a Groq client using the API key from st.secrets or session."""
    api_key = (
        st.secrets.get("GROQ_API_KEY", "")
        or st.session_state.get("groq_api_key", "")
    )
    if not api_key:
        st.error(
            "⚠️ Groq API key not found. "
            "Please add it via the key prompt on any generator page, "
            "or set GROQ_API_KEY in .streamlit/secrets.toml."
        )
        st.stop()
    return Groq(api_key=api_key)


def call_openai(
    prompt: str,
    model: str = GROQ_DEFAULT_MODEL,
    temperature: float = 0.8,
) -> str:
    """
    Call the Groq Chat API and return the response text.
    Function kept as `call_openai` so all pages work without rename.
    """
    try:
        client = get_groq_client()
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            max_tokens=1500,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"❌ Error generating response: {str(e)}"


def parse_json_response(text: str) -> dict:
    """
    Attempt to parse a JSON string returned by the LLM.
    Strips markdown fences if present.
    """
    # Remove ```json ... ``` fences if present
    text = re.sub(r"```json\s*", "", text)
    text = re.sub(r"```\s*", "", text)
    try:
        return json.loads(text.strip())
    except json.JSONDecodeError:
        return {}


# ─────────────────────────────────────────────
# UI helpers
# ─────────────────────────────────────────────

def copy_button(text: str, key: str = "copy"):
    """Render a copy-to-clipboard button using JS."""
    escaped = text.replace("`", "\\`").replace("$", "\\$")
    st.components.v1.html(
        f"""
        <button onclick="navigator.clipboard.writeText(`{escaped}`)"
            style="background:#0A66C2;color:white;border:none;padding:8px 18px;
                   border-radius:6px;cursor:pointer;font-size:14px;margin-top:6px;">
            📋 Copy to Clipboard
        </button>
        """,
        height=50,
    )


def download_button(text: str, filename: str = "linkedin_post.txt"):
    """Streamlit download button for a generated post."""
    st.download_button(
        label="⬇️ Download Post",
        data=text,
        file_name=filename,
        mime="text/plain",
    )


def post_card(content: str, title: str = "Generated Post"):
    """Render a styled post card."""
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #f8fbff, #eef4ff);
            border: 1px solid #c4d7f4;
            border-left: 4px solid #0A66C2;
            border-radius: 12px;
            padding: 20px 24px;
            margin: 12px 0;
            font-family: 'Segoe UI', sans-serif;
            line-height: 1.7;
            white-space: pre-wrap;
            word-wrap: break-word;
        ">
            <p style="color:#666;font-size:12px;margin:0 0 10px 0;text-transform:uppercase;letter-spacing:1px;">
                {title}
            </p>
            <div style="color:#1a1a1a;font-size:15px;">{content}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def apply_theme():
    """Apply the current theme (light or dark) based on session state."""
    if 'dark_mode' not in st.session_state:
        st.session_state.dark_mode = False

    if st.session_state.dark_mode:
        css = """
<style>
    /* Dark Mode Styles */
    body, .main, [data-testid="stAppViewContainer"] { background-color: #0E1117 !important; }
    body { color: #FAFAFA; }
    [data-testid="stSidebar"] { background: #161A23; }
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background-color: #1E222B !important;
        color: #FAFAFA !important;
        border: 1.5px solid #333;
        border-radius: 8px;
    }
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #0A66C2;
        box-shadow: 0 0 0 2px rgba(10,102,194,0.15);
    }
    .stSelectbox [data-baseweb="select"] div,
    .stMultiselect [data-baseweb="select"] div {
        background-color: #1E222B !important;
        color: #FAFAFA !important;
        border: 1.5px solid #333 !important;
        border-radius: 8px !important;
    }
    .stSelectbox [data-baseweb="select"]:focus div,
    .stMultiselect [data-baseweb="select"]:focus div {
        border-color: #0A66C2 !important;
        box-shadow: 0 0 0 2px rgba(10,102,194,0.15) !important;
    }
    [data-baseweb="popover"] { background-color: #1E222B !important; border: 1px solid #333 !important; }
    [data-baseweb="menu"] { background-color: #1E222B !important; }
    [data-baseweb="menuitem"] { color: #FAFAFA !important; background-color: #1E222B !important; }
    [data-baseweb="menuitem"]:hover { background-color: #333 !important; }
    [data-testid="stExpander"] { color: #FAFAFA !important; }
    [data-testid="stExpander"] svg { color: #FAFAFA !important; }
    h1, h2, h3, p, div, span, label { color: #FAFAFA !important; }
    .stButton > button {
        background-color: #0A66C2;
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: 600;
        padding: 0.4rem 1.2rem;
        transition: background 0.2s;
    }
    .stButton > button:hover { background-color: #004182; }
    .stTabs [data-baseweb="tab"] {
        font-weight: 600;
        color: #FAFAFA;
    }
    .stTabs [aria-selected="true"] {
        color: #0A66C2;
        border-bottom: 2px solid #0A66C2;
    }
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    header { visibility: hidden; }
</style>
"""
    else:
        css = """
<style>
    /* LinkedIn brand blue accent */
    .stButton > button {
        background-color: #0A66C2;
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: 600;
        padding: 0.4rem 1.2rem;
        transition: background 0.2s;
    }
    .stButton > button:hover { background-color: #004182; }

    /* Sidebar styling */
    [data-testid="stSidebar"] { background: #f3f6fb; }

    /* Input fields */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        border-radius: 8px;
        border: 1.5px solid #c4d7f4;
    }
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #0A66C2;
        box-shadow: 0 0 0 2px rgba(10,102,194,0.15);
    }

    /* Tab styling */
    .stTabs [data-baseweb="tab"] {
        font-weight: 600;
        color: #444;
    }
    .stTabs [aria-selected="true"] {
        color: #0A66C2;
        border-bottom: 2px solid #0A66C2;
    }

    /* Hide default Streamlit header/footer */
    #MainMenu { visibility: hidden; }
    footer    { visibility: hidden; }
    header    { visibility: hidden; }
</style>
"""

    st.markdown(css, unsafe_allow_html=True)


def sidebar_nav():
    """Render the sidebar navigation with LinkedIn branding."""
    with st.sidebar:
        # Dark Mode Toggle
        dark_mode = st.toggle("🌙 Dark Mode", value=st.session_state.get('dark_mode', False))
        st.session_state.dark_mode = dark_mode

        # Theme-aware colors
        if st.session_state.get('dark_mode', False):
            title_color = "#FAFAFA"
            subtitle_color = "#CCC"
        else:
            title_color = "#0A66C2"
            subtitle_color = "#888"

        st.markdown(
            f"""
            <div style="text-align:center;padding:10px 0 20px;">
                <span style="font-size:28px;">🔵</span>
                <h2 style="margin:4px 0 0;color:{title_color};font-size:18px;">LinkedIn AI</h2>
                <p style="color:{subtitle_color};font-size:12px;margin:2px 0 0;">Post Generator Suite</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if is_logged_in():
            user = current_user()
            st.markdown(f"👋 **{user.get('name', 'User')}**")
            st.divider()

            st.page_link("pages/dashboard.py",          label="🏠 Dashboard")
            st.page_link("pages/topic_generator.py",    label="✍️ Post Generator")
            st.page_link("pages/sample_post_generator.py", label="🎨 Style Generator")
            st.page_link("pages/post_improver.py",      label="⚡ Post Improver")
            st.page_link("pages/post_ideas.py",         label="💡 Post Ideas")
            st.page_link("pages/engagement_analyzer.py",label="📊 Engagement Analyzer")
            st.page_link("pages/style_trainer.py",      label="🧠 Style Trainer")
            st.page_link("pages/saved_posts.py",        label="💾 Saved Posts")

            st.divider()
            if st.button("🚪 Logout", use_container_width=True):
                logout()
                st.switch_page("pages/login.py")
        else:
            st.page_link("pages/login.py",  label="🔑 Login")
            st.page_link("pages/signup.py", label="📝 Sign Up")


def page_header(title: str, subtitle: str = ""):
    """Render a consistent page header."""
    if st.session_state.get('dark_mode', False):
        title_color = "#FAFAFA"
        subtitle_color = "#CCC"
        hr_color = "#333"
    else:
        title_color = "#0A66C2"
        subtitle_color = "#666"
        hr_color = "#e8f0fe"

    st.markdown(
        f"""
        <div style="padding: 10px 0 20px;">
            <h1 style="color:{title_color};margin-bottom:4px;">{title}</h1>
            <p style="color:{subtitle_color};font-size:15px;margin:0;">{subtitle}</p>
        </div>
        <hr style="border:none;border-top:2px solid {hr_color};margin-bottom:20px;">
        """,
        unsafe_allow_html=True,
    )
