"""
pages/saved_posts.py
---------------------
Feature 7 – View, copy, and delete saved LinkedIn posts.
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.database import init_db, get_saved_posts, delete_post
from utils.helpers import (
    sidebar_nav, require_login, current_user, page_header,
    copy_button, download_button, apply_theme,
)

st.set_page_config(page_title="Saved Posts · LinkedIn AI", page_icon="💾", layout="wide")
init_db()
apply_theme()

sidebar_nav()
require_login()
user = current_user()

page_header("💾 Saved Posts", f"Your personal LinkedIn post library")

# ── Fetch posts ────────────────────────────────────────────────────────────────
posts = get_saved_posts(user["id"])

# ── Header stats ───────────────────────────────────────────────────────────────
if posts:
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown(f"**{len(posts)} saved post{'s' if len(posts) != 1 else ''}** in your library")
    with col2:
        # Export all as one text file
        all_text = "\n\n" + "="*60 + "\n\n".join(
            [f"[{p['title']}]\n{p['content']}" for p in posts]
        )
        st.download_button(
            "⬇️ Export All",
            data=all_text,
            file_name="all_linkedin_posts.txt",
            mime="text/plain",
        )

    st.divider()

    # ── Post list ──────────────────────────────────────────────────────────────
    for post in posts:
        with st.container(border=True):
            c_title, c_date, c_del = st.columns([3, 2, 1])
            with c_title:
                st.markdown(f"**{post['title']}**")
            with c_date:
                st.caption(f"🕐 {post['created_at'][:16]}")
            with c_del:
                if st.button("🗑️ Delete", key=f"del_{post['id']}"):
                    delete_post(post["id"], user["id"])
                    st.success("Post deleted.")
                    st.rerun()

            # Preview (collapsed by default for long posts)
            preview_len = 300
            content = post["content"]
            if len(content) > preview_len:
                with st.expander("📄 View Full Post"):
                    st.markdown(
                        f"""
                        <div style="
                            background:#f8fbff;border:1px solid #c4d7f4;
                            border-radius:10px;padding:16px;
                            font-family:'Segoe UI',sans-serif;
                            line-height:1.7;white-space:pre-wrap;
                            color:#1a1a1a;font-size:14px;
                        ">{content}</div>
                        """,
                        unsafe_allow_html=True,
                    )
                    copy_button(content, key=f"copy_{post['id']}")
                    st.download_button(
                        "⬇️ Download",
                        data=content,
                        file_name=f"{post['title'][:30]}.txt",
                        mime="text/plain",
                        key=f"dl_{post['id']}",
                    )
            else:
                st.markdown(
                    f"""
                    <div style="
                        background:#f8fbff;border:1px solid #c4d7f4;
                        border-radius:10px;padding:16px;
                        font-family:'Segoe UI',sans-serif;
                        line-height:1.7;white-space:pre-wrap;
                        color:#1a1a1a;font-size:14px;margin-bottom:8px;
                    ">{content}</div>
                    """,
                    unsafe_allow_html=True,
                )
                copy_button(content, key=f"copy_{post['id']}")
                st.download_button(
                    "⬇️ Download",
                    data=content,
                    file_name=f"{post['title'][:30]}.txt",
                    mime="text/plain",
                    key=f"dl_{post['id']}",
                )

else:
    # Empty state
    st.markdown("""
    <div style="
        border: 2px dashed #c4d7f4; border-radius: 16px;
        padding: 80px 30px; text-align: center; color: #888;
        margin-top: 30px;
    ">
        <span style="font-size:56px;">💾</span>
        <h3 style="margin:16px 0 8px;color:#555;">No saved posts yet</h3>
        <p style="font-size:15px;">
            Generate posts using any tool and click <strong>Save Post</strong>
            to build your personal library.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.page_link("pages/topic_generator.py", label="✍️ Generate Your First Post →")
