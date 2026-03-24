"""
app.py
------
Entry-point for the LinkedIn AI Generator.
Initialises the database and redirects to login if not authenticated.
"""

import streamlit as st
import sys
import os

# Make sure sub-packages are importable regardless of working directory
sys.path.insert(0, os.path.dirname(__file__))

from database.database import init_db
from utils.helpers import is_logged_in, sidebar_nav

# ── Page config (must be the very first Streamlit call) ──────────────────────
st.set_page_config(
    page_title="LinkedIn AI Generator",
    page_icon="🔵",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Initialise DB on every cold start ────────────────────────────────────────
init_db()

sidebar_nav()

# ── Default landing page ──────────────────────────────────────────────────────
if not is_logged_in():
    st.switch_page("pages/login.py")
else:
    st.switch_page("pages/dashboard.py")
