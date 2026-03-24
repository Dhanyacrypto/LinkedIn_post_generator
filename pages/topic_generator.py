"""
pages/topic_generator.py
-------------------------
Feature 1 – Generate a LinkedIn post from topic inputs.
Includes hook generator, hashtag generator, CTA generator, and post variations.
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.database import init_db, save_post, get_style_profile
from utils.helpers import (
    sidebar_nav, require_login, current_user, page_header,
    call_openai, post_card, copy_button, download_button, apply_theme,
)
from utils.ai_prompts import (
    topic_post_prompt, topic_post_variations_prompt,
    hook_generator_prompt, hashtag_generator_prompt, cta_generator_prompt,
)

st.set_page_config(
    page_title="Post Generator · LinkedIn AI", 
    page_icon="✍️", 
    layout="wide",
)
init_db()
apply_theme()

sidebar_nav()
require_login()
user = current_user()

page_header(
    "✍️ LinkedIn Post Generator",
    "Generate professional LinkedIn posts from your topic details"
)

# ── API Key input (stored in session) ─────────────────────────────────────────
if not st.session_state.get("groq_api_key"):
    with st.expander("🔑 Enter your Groq API Key (required once per session)", expanded=True):
        key = st.text_input("Groq API Key", type="password", placeholder="gsk_...")
        if st.button("Save Key"):
            st.session_state["groq_api_key"] = key
            st.success("Groq API key saved for this session!")
            st.rerun()

# ── Style profile ─────────────────────────────────────────────────────────────
style_profile = get_style_profile(user["id"])
if style_profile:
    st.info(
        f"🧠 **Personal style active** — Tone: {style_profile['tone']} | "
        f"Structure: {style_profile['structure']} | Emojis: {style_profile['emoji_usage']}"
    )

st.markdown("---")

# ── Two-column layout ─────────────────────────────────────────────────────────
left, right = st.columns([1, 1], gap="large")

with left:
    st.markdown("#### 📝 Post Details")

    topic        = st.text_input("Topic *", placeholder="e.g. Machine Learning, Leadership")
    event        = st.text_input("Event / Achievement", placeholder="e.g. Attended PyCon 2025")
    organization = st.text_input("Organization", placeholder="e.g. Google, IIT Madras")
    key_learnings = st.text_area(
        "Key Learnings / Points",
        placeholder="What did you learn or achieve?",
        height=100,
    )
    audience = st.text_input("Target Audience", placeholder="e.g. Data Scientists, Founders")

    col_tone, col_len = st.columns(2)
    with col_tone:
        tone = st.selectbox("Tone", ["Professional", "Inspirational", "Storytelling", "Educational", "Conversational"])
    with col_len:
        length = st.selectbox("Post Length", ["Short", "Medium", "Long"])

    generate_btn = st.button("🚀 Generate Post", use_container_width=True, type="primary")

# ── Session state init ────────────────────────────────────────────────────────
if "generated_post"    not in st.session_state: st.session_state.generated_post    = ""
if "post_variations"   not in st.session_state: st.session_state.post_variations   = ""
if "generated_hooks"   not in st.session_state: st.session_state.generated_hooks   = ""
if "generated_hashtags"not in st.session_state: st.session_state.generated_hashtags= ""
if "generated_ctas"    not in st.session_state: st.session_state.generated_ctas    = ""

# ── Generate main post ────────────────────────────────────────────────────────
if generate_btn:
    if not topic:
        st.error("Please enter at least a topic.")
    else:
        with st.spinner("🤖 Generating your LinkedIn post..."):
            prompt = topic_post_prompt(
                topic, event, organization, key_learnings,
                tone, length, audience, style_profile
            )
            st.session_state.generated_post = call_openai(prompt)

        with st.spinner("🔄 Generating 2 alternative variations..."):
            var_prompt = topic_post_variations_prompt(st.session_state.generated_post)
            st.session_state.post_variations = call_openai(var_prompt)

with right:
    if st.session_state.generated_post:
        tab1, tab2, tab3, tab4, tab5 = st.tabs(
            ["📄 Main Post", "🔄 Variations", "🎣 Hooks", "#️⃣ Hashtags", "📣 CTA"]
        )

        # ── Tab 1: Main post ──────────────────────────────────────────────────
        with tab1:
            st.markdown("#### Generated LinkedIn Post")
            post_card(st.session_state.generated_post, "Your LinkedIn Post")
            copy_button(st.session_state.generated_post, key="copy_main")
            download_button(st.session_state.generated_post)

            col_regen, col_save = st.columns(2)
            with col_regen:
                if st.button("🔄 Regenerate", key="regen_main"):
                    with st.spinner("Regenerating..."):
                        prompt = topic_post_prompt(
                            topic, event, organization, key_learnings,
                            tone, length, audience, style_profile
                        )
                        st.session_state.generated_post = call_openai(prompt)
                    st.rerun()
            with col_save:
                if st.button("💾 Save Post", key="save_main"):
                    post_title = f"{topic} — {tone}"
                    save_post(user["id"], st.session_state.generated_post, post_title)
                    st.success("Post saved! ✅")

        # ── Tab 2: Variations ─────────────────────────────────────────────────
        with tab2:
            st.markdown("#### Alternative Variations")
            if st.session_state.post_variations:
                st.text_area("Variations", st.session_state.post_variations, height=350)
                copy_button(st.session_state.post_variations, key="copy_var")

        # ── Tab 3: Hooks ──────────────────────────────────────────────────────
        with tab3:
            st.markdown("#### 🎣 Opening Hook Generator")
            if st.button("Generate Hooks", key="gen_hooks"):
                with st.spinner("Generating hooks..."):
                    st.session_state.generated_hooks = call_openai(
                        hook_generator_prompt(topic, tone)
                    )
            if st.session_state.generated_hooks:
                st.markdown(st.session_state.generated_hooks)

        # ── Tab 4: Hashtags ───────────────────────────────────────────────────
        with tab4:
            st.markdown("#### #️⃣ Hashtag Generator")
            industry = st.text_input("Industry (optional)", key="hashtag_industry")
            if st.button("Generate Hashtags", key="gen_hashtags"):
                with st.spinner("Generating hashtags..."):
                    st.session_state.generated_hashtags = call_openai(
                        hashtag_generator_prompt(topic, industry)
                    )
            if st.session_state.generated_hashtags:
                st.code(st.session_state.generated_hashtags)
                copy_button(st.session_state.generated_hashtags, key="copy_hash")

        # ── Tab 5: CTA ────────────────────────────────────────────────────────
        with tab5:
            st.markdown("#### 📣 Call-To-Action Generator")
            if st.button("Generate CTAs", key="gen_ctas"):
                with st.spinner("Generating CTAs..."):
                    st.session_state.generated_ctas = call_openai(
                        cta_generator_prompt(topic)
                    )
            if st.session_state.generated_ctas:
                st.markdown(st.session_state.generated_ctas)

    else:
        # Placeholder before generation
        st.markdown("""
        <div style="
            border: 2px dashed #c4d7f4; border-radius: 12px;
            padding: 60px 30px; text-align: center; color: #888;
            margin-top: 40px;
        ">
            <span style="font-size:48px;">✍️</span>
            <p style="font-size:16px; margin-top:12px;">
                Fill in the details on the left<br>and click <strong>Generate Post</strong>
            </p>
        </div>
        """, unsafe_allow_html=True)
