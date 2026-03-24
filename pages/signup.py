"""
pages/signup.py
---------------
User signup / registration page.
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.database import init_db, create_user
from utils.helpers import sidebar_nav, is_logged_in

st.set_page_config(page_title="Sign Up · LinkedIn AI", page_icon="🔵", layout="centered")
init_db()

st.markdown("""
<style>
    .stButton > button {
        background-color: #0A66C2; color: white; border: none;
        border-radius: 8px; font-weight: 600; width: 100%;
        padding: 0.5rem; margin-top: 6px;
    }
    .stButton > button:hover { background-color: #004182; }
    #MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

sidebar_nav()

if is_logged_in():
    st.switch_page("pages/dashboard.py")

st.markdown("<br>", unsafe_allow_html=True)
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.markdown("""
    <div style="text-align:center; padding: 30px 0 10px;">
        <span style="font-size:48px;">🔵</span>
        <h1 style="color:#0A66C2; margin:8px 0 4px; font-size:28px;">Create Your Account</h1>
        <p style="color:#666; font-size:15px;">Join thousands of professionals</p>
    </div>
    """, unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown("### 📝 Sign Up")

        name     = st.text_input("Full Name",        placeholder="Jane Smith")
        email    = st.text_input("Email Address",    placeholder="you@example.com")
        password = st.text_input("Password",         type="password", placeholder="Min. 6 characters")
        confirm  = st.text_input("Confirm Password", type="password", placeholder="Re-enter password")

        if st.button("Create Account", use_container_width=True):
            # Validation
            if not all([name, email, password, confirm]):
                st.error("Please fill in all fields.")
            elif len(password) < 6:
                st.error("Password must be at least 6 characters.")
            elif password != confirm:
                st.error("Passwords do not match.")
            elif "@" not in email:
                st.error("Please enter a valid email address.")
            else:
                success = create_user(name.strip(), email.strip().lower(), password)
                if success:
                    st.success("Account created successfully! Please log in.")
                    st.balloons()
                    st.page_link("pages/login.py", label="Go to Login →")
                else:
                    st.error("An account with this email already exists.")

        st.markdown("---")
        st.markdown(
            "<p style='text-align:center;color:#555;font-size:14px;'>"
            "Already have an account?</p>",
            unsafe_allow_html=True,
        )
        st.page_link("pages/login.py", label="🔑 Sign in →")
