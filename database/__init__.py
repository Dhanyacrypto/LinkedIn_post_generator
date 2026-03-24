# database/__init__.py
from .database import (
    init_db, create_user, authenticate_user, get_user_by_id,
    save_post, get_saved_posts, delete_post,
    save_style_profile, get_style_profile
)
