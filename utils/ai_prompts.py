"""
utils/ai_prompts.py
-------------------
All prompt-engineering templates for the LinkedIn AI Generator.
Keeping prompts in one place makes them easy to tweak and reuse.
"""

# ─────────────────────────────────────────────
# 1. Topic-based post generator
# ─────────────────────────────────────────────

def topic_post_prompt(
    topic: str,
    event: str,
    organization: str,
    key_learnings: str,
    tone: str,
    length: str,
    audience: str,
    style_profile: dict = None,
) -> str:
    """Build the main topic-based LinkedIn post prompt."""

    length_guide = {
        "Short":  "Keep the post under 150 words.",
        "Medium": "Write 150–300 words.",
        "Long":   "Write 300–500 words.",
    }.get(length, "Write 150–300 words.")

    style_hint = ""
    if style_profile and style_profile.get("tone"):
        style_hint = f"""
PERSONAL STYLE PROFILE (match this):
- Tone: {style_profile['tone']}
- Emoji usage: {style_profile['emoji_usage']}
- Structure: {style_profile['structure']}
- Hashtag count: {style_profile['hashtag_count']}
- Paragraph style: {style_profile['paragraph_style']}
"""

    return f"""
You are a professional LinkedIn content writer. Create an engaging LinkedIn post with the details below.

DETAILS:
- Topic: {topic}
- Event / Achievement: {event}
- Organization: {organization}
- Key Learnings: {key_learnings}
- Tone: {tone}
- Target Audience: {audience}
- Length: {length_guide}
{style_hint}

POST REQUIREMENTS:
1. Start with a powerful, attention-grabbing HOOK (1–2 sentences).
2. Use structured paragraphs with spacing.
3. Include relevant emojis where appropriate (not excessive).
4. End with a compelling Call-To-Action.
5. Add 5–8 relevant LinkedIn hashtags at the bottom.
6. Do NOT use generic openers like "I'm excited to share…"

Return ONLY the LinkedIn post text, no extra commentary.
"""


def topic_post_variations_prompt(original_post: str) -> str:
    """Prompt to generate 2 alternative variations of an existing post."""
    return f"""
Below is a LinkedIn post. Generate exactly 2 alternative variations of it.
Each variation should have a different hook and structure but convey the same core message.
Label them as:
--- VARIATION 1 ---
(post text)

--- VARIATION 2 ---
(post text)

ORIGINAL POST:
{original_post}
"""


# ─────────────────────────────────────────────
# 2. Sample-style post generator
# ─────────────────────────────────────────────

def sample_style_prompt(
    sample_post: str,
    event: str,
    organization: str,
    topics: str,
    experience: str,
    takeaway: str,
) -> str:
    return f"""
You are an expert LinkedIn ghostwriter. Study the writing style of the sample post below.

SAMPLE POST (analyse the style, tone, structure, emoji usage, hashtags):
\"\"\"
{sample_post}
\"\"\"

Now write a BRAND-NEW LinkedIn post using the SAME writing style but with the following new content:
- Event / Achievement: {event}
- Organization: {organization}
- Topics Covered: {topics}
- Personal Experience: {experience}
- Key Takeaway: {takeaway}

Match the original post's:
- Tone and voice
- Sentence length and rhythm
- Emoji density
- Hashtag style
- Hook pattern
- Paragraph structure

Return ONLY the new LinkedIn post, no commentary.
"""


# ─────────────────────────────────────────────
# 3. Post improver
# ─────────────────────────────────────────────

def post_improver_prompt(original_post: str) -> str:
    return f"""
You are a senior LinkedIn content strategist. Rewrite the post below to make it:
- More engaging and scroll-stopping
- More professionally polished
- Easier to read (use spacing and short paragraphs)
- Better structured (hook → story → insight → CTA)
- Emotionally resonant for a professional audience

Keep the author's core message and personality intact.

ORIGINAL POST:
\"\"\"
{original_post}
\"\"\"

Return ONLY the improved LinkedIn post, no extra commentary.
"""


# ─────────────────────────────────────────────
# 4. Post idea generator
# ─────────────────────────────────────────────

def post_ideas_prompt(topic: str) -> str:
    return f"""
You are a LinkedIn content strategist. Generate 8 creative and engaging LinkedIn post ideas for the topic: "{topic}".

For each idea provide:
- A catchy post title / concept
- A 1-sentence description of what the post covers
- The recommended tone (e.g., Inspirational, Educational, Story-driven, Controversial, How-to)

Format as a numbered list. Be specific and creative — avoid generic ideas.
"""


# ─────────────────────────────────────────────
# 5. Engagement analyzer
# ─────────────────────────────────────────────

def engagement_analyzer_prompt(post: str) -> str:
    return f"""
You are a LinkedIn engagement expert. Analyze the following LinkedIn post and provide structured feedback.

POST:
\"\"\"
{post}
\"\"\"

Provide your analysis in this exact format:

ENGAGEMENT SCORE: X/10

HOOK EFFECTIVENESS:
(rate: Strong / Average / Weak — explain why in 2-3 sentences)

READABILITY:
(rate: Easy / Moderate / Hard — explain in 2-3 sentences)

EMOTIONAL APPEAL:
(rate: High / Medium / Low — explain briefly)

CALL-TO-ACTION:
(present: Yes/No — is it effective? explain)

HASHTAG QUALITY:
(rate: Good / Average / Poor — explain briefly)

TOP 3 IMPROVEMENTS:
1. (specific suggestion)
2. (specific suggestion)
3. (specific suggestion)

REWRITTEN HOOK (suggestion):
(provide one improved opening line)
"""


# ─────────────────────────────────────────────
# 6. Personal style trainer (analyser)
# ─────────────────────────────────────────────

def style_trainer_prompt(posts: str) -> str:
    return f"""
You are a writing style analyst. Analyse the following LinkedIn posts written by the same person and extract their personal writing style profile.

POSTS:
\"\"\"
{posts}
\"\"\"

Return your analysis in this EXACT JSON format (no markdown fences, pure JSON):
{{
  "tone": "<e.g. Inspirational | Professional | Conversational | Storytelling>",
  "emoji_usage": "<None | Low | Medium | High>",
  "structure": "<e.g. Storytelling | Bullet-points | Short paragraphs | Listicle>",
  "hashtag_count": "<e.g. 3-5 | 5-8 | 0-2>",
  "paragraph_style": "<e.g. Short punchy lines | Long flowing paragraphs | Mixed>",
  "raw_analysis": "<3-5 sentence narrative description of their unique writing voice>"
}}
"""


# ─────────────────────────────────────────────
# 7. Hook generator
# ─────────────────────────────────────────────

def hook_generator_prompt(topic: str, tone: str) -> str:
    return f"""
Generate 3 powerful attention-grabbing opening lines (hooks) for a LinkedIn post about: "{topic}".
Tone: {tone}

Rules:
- Each hook must be 1-2 sentences maximum.
- Make them curiosity-driven, surprising, or emotionally engaging.
- Do NOT start with "I am excited to share" or similar clichés.
- Number them 1, 2, 3.

Return only the 3 hooks, no extra commentary.
"""


# ─────────────────────────────────────────────
# 8. Hashtag generator
# ─────────────────────────────────────────────

def hashtag_generator_prompt(topic: str, industry: str = "") -> str:
    return f"""
Generate 10 highly relevant LinkedIn hashtags for a post about: "{topic}".
Industry/Context: {industry if industry else "General professional"}

Rules:
- Mix popular hashtags (1M+ posts) with niche ones (10K–100K posts).
- Return only the hashtags, one per line, each starting with #.
- Order from most to least relevant.
"""


# ─────────────────────────────────────────────
# 9. Call-to-action generator
# ─────────────────────────────────────────────

def cta_generator_prompt(post_topic: str) -> str:
    return f"""
Generate 5 engaging Call-To-Action (CTA) prompts for a LinkedIn post about: "{post_topic}".

Each CTA should:
- Invite comments, shares, or connection.
- Feel natural and conversational, not salesy.
- Be 1-2 sentences maximum.

Return a numbered list of 5 CTAs only, no commentary.
"""
