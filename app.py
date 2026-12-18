I upgraded the characters across the **entire app** (Adventure Dash, all 7 Hugs, Stories, Argue in Jungle, and the Secret VIP Hug) to cute **Chibi Hala & Rahul** characters with **`HALA`** written on her T-shirt and **`RAHUL`** written on yours—plus all the new ideas integrated into the game!

### ✨ What Was Added & Upgraded
1. **New Chibi Characters with Name T-Shirts (`HALA` & `RAHUL`):**
   - Cute cartoon **Chibi Hala** (flowing dark hair, bangs, pink bow, pink shirt with **`HALA`** across the chest) and **Chibi Rahul** (styled hair, outfit from your sidebar choice, **`RAHUL`** across the chest).
   - Added a **Character Style** switch in the sidebar so she can even toggle between **`👫 Chibi Hala & Rahul`** (default) and **`🧸 Cute Teddies`** (which also keep `HALA` and `RAHUL` on their shirts!).
2. **Live Couple Banter (Speech Bubbles in *Adventure Dash*):**
   - Real-time speech bubbles pop up above your heads as you run (*"Save a bite for me!! 🍫"*, *"Bodyguard mode ON! 💪"*, *"Rahulll help! 😣"*, *"Told you I'd win!! 😌👑"*).
3. **Expressive Real-Time Faces:**
   - Characters switch to **😍 Heart Eyes** during *Hug Shield*, *Kiss Magnet*, and after beating *500 pts*, **😣 Shocked/Dizzy faces** when hitting an obstacle, **😤 Pouty faces** when arguing in *Argue in Jungle*, and **😴 Sleeping faces** in the *Goodnight Hug*.

---

### 💻 Complete Updated Code

```python
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

# ==============================================================================
# PAGE CONFIGURATION
# ==============================================================================
st.set_page_config(
    page_title="Hala's Hug Collection 💗",
    page_icon="🧸",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ==============================================================================
# 🛠️ PERSONALIZE THIS SECTION FOR HALA
# ==============================================================================
GIRLFRIEND_NAME = "Hala"
YOUR_NAME = "Rahul"
RAHUL_HIGH_SCORE = 500  # Score she needs to beat in Adventure Dash!

# Customize the 3 questions to unlock Secret Hug #8 (answers are checked lowercase)
QUIZ_QUESTIONS = [
    {
        "question": "1. Who loves the other person a tiny bit more? 😉",
        "options": ["Hala", "Rahul", "Both equally (trick question!)"],
        "answer": "Rahul",
    },
    {
        "question": "2. What is my favorite nickname for you?",
        "placeholder": "Type it here (e.g., sweetheart)...",
        "answer": "sweetheart",  # <-- Change to her real nickname!
    },
    {
        "question": "3. What is the one thing I can never resist doing when I see you?",
        "options": ["Hugging you forever", "Stealing your snacks", "Both!"],
        "answer": "Hugging you forever",
    },
]

# Customize the Jar of Reasons Why I Love You
REASONS_I_LOVE_YOU = [
    "The way your smile instantly makes my worst days disappear.",
    "How safe and calm I feel whenever I'm talking to you.",
    "Your cute laugh—honestly my favorite sound in the world.",
    "How strong, kind, and caring you are even when things get tough.",
    "The way you look at me like I'm the only person in the room.",
    "Because even from miles away, you still feel like home.",
    "Every little inside joke only the two of us understand.",
    "Because you're Hala, and nobody else could ever compare.",
]

# Instant Smile Notes (for the Instant Smile Machine & Bonus Smile pops!)
INSTANT_SMILE_NOTES = [
    f"📰 Breaking News: {GIRLFRIEND_NAME}'s smile has officially been declared the cutest thing on the planet!",
    f"📈 Fun Fact: Thinking about you instantly upgrades {YOUR_NAME}'s mood by 1000%.",
    f"🔔 Notification Check: You are literally my favorite person to see on my screen.",
    f"⚠️ Warning: Extreme levels of hugs and forehead kisses waiting for you next time we meet!",
    f"☀️ Little Reminder: Even on your quietest days, you make my world so much brighter.",
    f"🏆 Award Unlocked: Best Girlfriend in the Universe goes to... {GIRLFRIEND_NAME}! (No competition allowed.)",
    f"🧸 Secret: If hugs could travel through Wi-Fi, your phone would be vibrating non-stop right now.",
]

# Hidden Easter Egg Love Letter (revealed when she clicks the secret footer sparkle 3 times)
SECRET_LOVE_LETTER = f"""
My dearest {GIRLFRIEND_NAME},<br><br>
You found the hidden letter! I made this little corner of the internet just for you, 
so that whenever I'm not physically right next to you, you never have to doubt how loved you are.<br><br>
Every hug in here is a promise for a real one the very next time I hold you.<br><br>
Forever yours,<br>
<b>{YOUR_NAME} ❤️</b>
"""

# ==============================================================================
# 📖 SCENARIOS: STORIES, SURPRISES & ARCADE ADVENTURES
# ==============================================================================
SCENARIOS = {
    "missing_her_story": {
        "type": "story",
        "title": "🥺 Scenario 1: The Night I Missed You Too Much",
        "subtitle": "A little story about what happens when you're not around...",
        "night_vibe": True,
        "has_guess": True,
        "pages": [
            (
                "🌙 <b>Chapter 1: An Ordinary Quiet Night... Almost.</b><br><br>"
                "It started as a completely normal, quiet evening. I told myself I was going to stay super focused "
                "and get all my things done without any distractions.<br><br>"
                "That plan lasted approximately <b>five minutes</b>.<br><br>"
                "I kept checking my phone for no reason, just hoping to see your name pop up. "
                "Then I caught myself smiling at nothing at all, just thinking about your voice and how effortlessly "
                "you make even the most ordinary days feel special. Suddenly, the whole room felt way too quiet without you."
            ),
            (
                "✨ <b>Chapter 2: Blame the Stars (and Your Smile).</b><br><br>"
                "So I took a quiet breather, looked up at the night sky, and realized something very simple:<br><br>"
                "<i>No matter how busy a day gets, my favorite part of every day is still you.</i><br><br>"
                f"Since I couldn't walk right up to {GIRLFRIEND_NAME} and steal a real hug at that moment, "
                "I decided to put all that missing-you energy into making a tiny secret just to see you smile."
            ),
            (
                "💌 <b>Chapter 3: The Little Twist...</b><br><br>"
                "Want to know what I put together while missing you?<br><br>"
                "Look right around you—<b>you're literally inside it right now.</b> ❤️<br><br>"
                "Every button, every little character, and every goofy line on this page is just my way of wrapping my arms around you from afar. "
                "Wait... there's one more little surprise waiting inside the envelope below!"
            ),
        ],
        "surprise_title": f"🌟 Surprise Note for {GIRLFRIEND_NAME}",
        "surprise_message": (
            f"If this made you smile even a tiny bit, my mission worked! 🥰<br><br>"
            f"<b>Official Promise:</b> Whenever we meet next, you are getting <b>one extra-long, zero-escape hug</b> "
            f"for every single minute I spent missing you while putting this together.<br><br>"
            f"— Forever thinking about you, <b>{YOUR_NAME}</b> 💗"
        ),
    },
    "little_reminder_story": {
        "type": "story",
        "title": "🌸 Scenario 2: Whenever You Need a Little Reminder",
        "subtitle": "Open this anytime you want a soft smile and a confidence boost...",
        "night_vibe": False,
        "has_guess": False,
        "pages": [
            (
                "🌷 <b>Chapter 1: Just In Case You Forgot Today...</b><br><br>"
                "Life gets noisy sometimes. Between tiring days, random stress, and overthinking, "
                "it's easy to forget just how wonderful you really are.<br><br>"
                "So let me pause everything for ten seconds and remind you of a few facts:"
            ),
            (
                "💖 <b>Chapter 2: The Truth About You.</b><br><br>"
                "1. You have a heart that makes the people around you feel genuinely cared for.<br>"
                "2. Your smile has the magical ability to turn my whole day around in two seconds.<br>"
                f"3. No matter what kind of day you're having, you are <b>always</b> enough, and you are <b>always</b> deeply loved by {YOUR_NAME}."
            ),
        ],
        "surprise_title": f"🎀 Golden Smile Guarantee for {GIRLFRIEND_NAME}",
        "surprise_message": (
            f"You officially have a <b>Lifetime Supply of {YOUR_NAME} Cheering For You!</b> 🎉<br><br>"
            f"Bad day? Tell me. Good day? Tell me first. Random thought at 2 AM? Tell me anyway. "
            f"I'm always in your corner, sweetheart. 💕"
        ),
    },
    "argue_in_jungle": {
        "type": "arcade",
        "title": "🕹️ Scenario 3: Argue in Jungle (Story Game)",
        "subtitle": "Lost in the wild, arguing over directions, surviving together & falling in love! 🌴❤️",
        "night_vibe": True,
    },
}

# Optional Voice Notes: If you create an "audio/" folder and add .mp3/.wav files
# named after the hug IDs (e.g., audio/miss_you.mp3), they will automatically appear!
AUDIO_FILES = {
    "miss_you": "audio/miss_you.mp3",
    "never_ending": "audio/never_ending.mp3",
    "forehead_kiss": "audio/forehead_kiss.mp3",
    "tightest": "audio/tightest.mp3",
    "bad_day": "audio/bad_day.mp3",
    "surprise": "audio/surprise.mp3",
    "goodnight": "audio/goodnight.mp3",
    "dash_cheer": "audio/dash_cheer.mp3",
}


# ==============================================================================
# HELPER FUNCTIONS
# ==============================================================================
def get_ist_hour():
    ist = timezone(timedelta(hours=5, minutes=30))
    return datetime.now(ist).hour


def play_optional_audio(audio_key: str, caption_text: str = ""):
    path_str = AUDIO_FILES.get(audio_key, "")
    if path_str and Path(path_str).exists():
        st.caption(caption_text or f"🎙️ Voice message from {YOUR_NAME}:")
        st.audio(path_str)


def claim_hug(hug_id: str):
    if hug_id not in st.session_state.unlocked_hugs:
        st.session_state.unlocked_hugs.add(hug_id)
    st.session_state.total_hugs += 1


def reset_jungle_game():
    st.session_state.jungle_stage = 1
    st.session_state.jungle_love = 75
    st.session_state.jungle_hp = 100
    st.session_state.jungle_log = ""
    st.session_state.jungle_argued = False
    st.session_state.jungle_survived_tasks = set()


# ==============================================================================
# SESSION STATE INITIALIZATION
# ==============================================================================
defaults = {
    "active_view": "menu",  # 'menu', 'hug', 'game', 'stories', 'quiz', 'vouchers'
    "selected_hug": None,
    "unlocked_hugs": set(),
    "total_hugs": 0,
    "squeeze_power": 0,
    "umbrella_called": False,
    "gift_opened": False,
    "quiz_passed": False,
    "current_reason": None,
    "easter_egg_clicks": 0,
    "claimed_vouchers": [],
    "teddy_outfit": "Rahul's Hoodie",
    "char_style": "👫 Chibi Hala & Rahul",
    "mood": None,
    # Stories & Surprises state keys
    "selected_scenario": None,
    "story_step": 0,
    "story_surprise_opened": False,
    "completed_stories": set(),
    "chapter_guess": None,
    "instant_smile": None,
    "bonus_smile_note": None,
    # Argue in Jungle state keys
    "jungle_stage": 1,
    "jungle_love": 75,
    "jungle_hp": 100,
    "jungle_log": "",
    "jungle_argued": False,
    "jungle_survived_tasks": set(),
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ==============================================================================
# CUSTOM CSS STYLING
# ==============================================================================
active_scenario_night = (
    st.session_state.active_view == "stories"
    and st.session_state.selected_scenario in SCENARIOS
    and SCENARIOS[st.session_state.selected_scenario].get("night_vibe", False)
)

is_night_vibe = (
    st.session_state.selected_hug == "goodnight"
    or st.session_state.mood == "Sleepy 🌙"
    or active_scenario_night
)

bg_gradient = (
    "linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #2b1d3d 100%)"
    if is_night_vibe
    else "linear-gradient(135deg, #fff0f5 0%, #ffe4ec 50%, #fff7f9 100%)"
)
text_color = "#fce4ec" if is_night_vibe else "#4a2c3a"
card_bg = "rgba(255, 255, 255, 0.08)" if is_night_vibe else "rgba(255, 255, 255, 0.85)"
card_border = "rgba(255, 182, 193, 0.35)" if is_night_vibe else "#ffc2d1"

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@500;600;700&display=swap');

    .stApp {{
        background: {bg_gradient};
        color: {text_color};
        font-family: 'Quicksand', sans-serif;
    }}

    h1, h2, h3, h4, p, span, label, div {{
        font-family: 'Quicksand', sans-serif;
    }}

    .hero-box {{
        background: {card_bg};
        border: 2px solid {card_border};
        border-radius: 24px;
        padding: 22px;
        text-align: center;
        box-shadow: 0 10px 30px rgba(255, 105, 135, 0.12);
        margin-bottom: 18px;
    }}

    .hug-msg-box {{
        background: {card_bg};
        border-left: 6px solid #ff5c8a;
        border-radius: 16px;
        padding: 18px 22px;
        font-size: 1.12rem;
        line-height: 1.6;
        box-shadow: 0 6px 20px rgba(255, 92, 138, 0.12);
        margin: 14px 0;
    }}

    .story-card {{
        background: {card_bg};
        border: 2px solid {card_border};
        border-radius: 20px;
        padding: 22px 24px;
        font-size: 1.06rem;
        line-height: 1.75;
        box-shadow: 0 8px 24px rgba(255, 92, 138, 0.14);
        margin: 14px 0;
    }}

    .arcade-hud {{
        background: rgba(15, 23, 42, 0.85);
        border: 2px solid #00f5d4;
        border-radius: 16px;
        padding: 12px 16px;
        margin-bottom: 12px;
        color: #f8fafc;
        box-shadow: 0 0 16px rgba(0, 245, 212, 0.25);
    }}

    .reason-pill {{
        background: linear-gradient(90deg, #ff758f, #ff8fa3);
        color: white;
        padding: 16px 20px;
        border-radius: 18px;
        font-weight: 600;
        text-align: center;
        margin: 12px 0;
        box-shadow: 0 6px 15px rgba(255, 117, 143, 0.3);
    }}

    div.stButton > button {{
        border-radius: 16px;
        font-weight: 700;
        border: 2px solid #ffb3c6;
        transition: all 0.2s ease;
        padding: 0.55rem 1rem;
    }}

    div.stButton > button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(255, 92, 138, 0.25);
        border-color: #ff4d79;
    }}

    .badge-pill {{
        display: inline-block;
        background: #ff4d79;
        color: white;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 700;
        margin: 4px;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# CHARACTER SVG GENERATOR (CHIBI HALA & RAHUL OR TEDDY MODE, WITH NAME SHIRTS!)
# ==============================================================================
def get_rahul_shirt_colors():
    outfit = st.session_state.teddy_outfit
    if outfit == "Rahul's Hoodie":
        return "#4a6fa5", "#355070"  # navy hoodie
    elif outfit == "Cozy Pajamas":
        return "#64b5f6", "#2196f3"  # cozy blue PJs
    return "#52b788", "#2d6a4f"      # casual sage tee


def get_character_svg(
    is_hala: bool = False,
    shirt: str = "#4a6fa5",
    accent: str = "#355070",
    sad: bool = False,
    sleeping: bool = False,
    love_eyes: bool = False,
    open_arms: bool = False,
    extra_class: str = "",
):
    label = GIRLFRIEND_NAME.upper() if is_hala else YOUR_NAME.upper()
    use_chibi = st.session_state.char_style.startswith("👫")

    shirt_text_svg = (
        f'<text x="55" y="88" text-anchor="middle" '
        f'font-family="Quicksand, Arial, sans-serif" font-size="8.8" font-weight="800" '
        f'fill="#ffffff" stroke="rgba(0,0,0,0.45)" stroke-width="2" paint-order="stroke" '
        f'letter-spacing="0.4">{label}</text>'
    )

    if not use_chibi:
        # Teddy Mode (still wears HALA / RAHUL on T-shirt!)
        fur = "#e0a97d" if is_hala else "#c68b59"
        muzzle = "#fae1dd" if is_hala else "#f3d5b5"
        if sleeping:
            eyes = (
                '<path d="M41 46 Q45 50 49 46" stroke="#3d2314" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
                '<path d="M61 46 Q65 50 69 46" stroke="#3d2314" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
            )
        elif love_eyes:
            eyes = (
                '<text x="45" y="48" text-anchor="middle" font-size="10">💗</text>'
                '<text x="65" y="48" text-anchor="middle" font-size="10">💗</text>'
            )
        else:
            eyes = (
                '<circle cx="45" cy="45" r="3.5" fill="#2d1a10"/><circle cx="44" cy="44" r="1.2" fill="white"/>'
                '<circle cx="65" cy="45" r="3.5" fill="#2d1a10"/><circle cx="64" cy="44" r="1.2" fill="white"/>'
            )
        mouth = (
            '<path d="M51 58 Q55 54 59 58" stroke="#3d2314" stroke-width="2" fill="none" stroke-linecap="round"/>'
            if sad else
            '<path d="M50 55 Q55 60 60 55" stroke="#3d2314" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
        )
        bow_svg = (
            '<circle cx="70" cy="24" r="4" fill="#ff4d79"/>'
            '<polygon points="70,24 80,18 80,30" fill="#ff758f"/>'
            '<polygon points="70,24 60,18 60,30" fill="#ff758f"/>'
            if is_hala else ""
        )
        arms_svg = (
            f'<ellipse cx="16" cy="68" rx="16" ry="8" transform="rotate(-24 16 68)" fill="{fur}"/>'
            f'<ellipse cx="94" cy="68" rx="16" ry="8" transform="rotate(24 94 68)" fill="{fur}"/>'
            if open_arms else
            f'<ellipse cx="29" cy="78" rx="9" ry="15" transform="rotate(28 29 78)" fill="{fur}"/>'
            f'<ellipse cx="81" cy="78" rx="9" ry="15" transform="rotate(-28 81 78)" fill="{fur}"/>'
        )
        return f"""
        <svg viewBox="0 0 110 120" width="115" height="125" class="{extra_class}">
          <circle cx="33" cy="28" r="11" fill="{fur}"/><circle cx="33" cy="28" r="6" fill="{muzzle}"/>
          <circle cx="77" cy="28" r="11" fill="{fur}"/><circle cx="77" cy="28" r="6" fill="{muzzle}"/>
          {bow_svg}
          <ellipse cx="55" cy="84" rx="24" ry="24" fill="{shirt}"/>
          <ellipse cx="55" cy="86" rx="17" ry="14" fill="{accent}" opacity="0.35"/>
          {arms_svg}
          <ellipse cx="41" cy="105" rx="9" ry="6" fill="{fur}"/>
          <ellipse cx="69" cy="105" rx="9" ry="6" fill="{fur}"/>
          {shirt_text_svg}
          <circle cx="55" cy="46" r="25" fill="{fur}"/>
          <ellipse cx="55" cy="53" rx="12" ry="9" fill="{muzzle}"/>
          <circle cx="38" cy="52" r="4.5" fill="#ff8fa3" opacity="0.6"/>
          <circle cx="72" cy="52" r="4.5" fill="#ff8fa3" opacity="0.6"/>
          <ellipse cx="55" cy="49" rx="4" ry="3" fill="#3d2314"/>
          {eyes}
          {mouth}
        </svg>
        """

    # Chibi Human Hala & Rahul Mode!
    skin = "#f8d3b8"
    hair = "#2c1810" if is_hala else "#1f1614"

    back_hair_svg = (
        f'<path d="M27 46 Q24 84 36 90 L74 90 Q86 84 83 46 Z" fill="{hair}"/>'
        if is_hala else ""
    )

    front_hair_svg = (
        f'<path d="M30 43 Q32 18 55 18 Q78 18 80 43 Q70 30 57 34 Q44 30 30 43 Z" fill="{hair}"/>'
        f'<circle cx="74" cy="24" r="4" fill="#ff4d79"/>'
        f'<polygon points="74,24 83,18 83,29" fill="#ff758f"/>'
        f'<polygon points="74,24 65,18 65,29" fill="#ff758f"/>'
        if is_hala else
        f'<path d="M30 42 Q31 16 55 16 Q79 16 80 42 Q71 27 61 32 Q51 24 41 32 Q35 29 30 42 Z" fill="{hair}"/>'
    )

    if sleeping:
        eyes = (
            '<path d="M40 46 Q45 50 50 46" stroke="#2d1a10" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
            '<path d="M60 46 Q65 50 70 46" stroke="#2d1a10" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
        )
    elif love_eyes:
        eyes = (
            '<text x="45" y="48" text-anchor="middle" font-size="10">💗</text>'
            '<text x="65" y="48" text-anchor="middle" font-size="10">💗</text>'
        )
    elif sad:
        eyes = (
            '<path d="M40 42 L49 45" stroke="#2d1a10" stroke-width="2" stroke-linecap="round"/>'
            '<path d="M70 42 L61 45" stroke="#2d1a10" stroke-width="2" stroke-linecap="round"/>'
            '<circle cx="45" cy="48" r="3" fill="#2d1a10"/>'
            '<circle cx="65" cy="48" r="3" fill="#2d1a10"/>'
        )
    else:
        eyes = (
            '<circle cx="45" cy="46" r="3.6" fill="#2d1a10"/><circle cx="43.8" cy="44.8" r="1.3" fill="white"/>'
            '<circle cx="65" cy="46" r="3.6" fill="#2d1a10"/><circle cx="63.8" cy="44.8" r="1.3" fill="white"/>'
        )

    mouth = (
        '<path d="M50 57 Q55 53 60 57" stroke="#8d4b3e" stroke-width="2" fill="none" stroke-linecap="round"/>'
        if sad else
        '<path d="M49 55 Q55 61 61 55" stroke="#8d4b3e" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    )

    arms_svg = (
        f'<line x1="34" y1="74" x2="10" y2="62" stroke="{shirt}" stroke-width="10" stroke-linecap="round"/>'
        f'<circle cx="9" cy="61" r="5" fill="{skin}"/>'
        f'<line x1="76" y1="74" x2="100" y2="62" stroke="{shirt}" stroke-width="10" stroke-linecap="round"/>'
        f'<circle cx="101" cy="61" r="5" fill="{skin}"/>'
        if open_arms else
        f'<ellipse cx="29" cy="81" rx="7" ry="13" transform="rotate(22 29 81)" fill="{shirt}"/>'
        f'<circle cx="25" cy="92" r="4.5" fill="{skin}"/>'
        f'<ellipse cx="81" cy="81" rx="7" ry="13" transform="rotate(-22 81 81)" fill="{shirt}"/>'
        f'<circle cx="85" cy="92" r="4.5" fill="{skin}"/>'
    )

    return f"""
    <svg viewBox="0 0 110 120" width="115" height="125" class="{extra_class}">
      {back_hair_svg}
      <!-- Legs & Shoes -->
      <rect x="40" y="98" width="10" height="14" rx="4" fill="#334155"/>
      <rect x="60" y="98" width="10" height="14" rx="4" fill="#334155"/>
      <ellipse cx="45" cy="112" rx="7" ry="4" fill="#1e293b"/>
      <ellipse cx="65" cy="112" rx="7" ry="4" fill="#1e293b"/>
      <!-- Shirt / Hoodie -->
      <rect x="31" y="67" width="48" height="36" rx="15" fill="{shirt}"/>
      <path d="M44 67 Q55 75 66 67" fill="none" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>
      {arms_svg}
      {shirt_text_svg}
      <!-- Neck & Ears & Face -->
      <rect x="49" y="61" width="12" height="9" rx="4" fill="{skin}"/>
      <circle cx="30" cy="48" r="5" fill="{skin}"/>
      <circle cx="80" cy="48" r="5" fill="{skin}"/>
      <circle cx="55" cy="45" r="24" fill="{skin}"/>
      <!-- Rosy Cheeks -->
      <circle cx="39" cy="53" r="4.2" fill="#ff8fa3" opacity="0.65"/>
      <circle cx="71" cy="53" r="4.2" fill="#ff8fa3" opacity="0.65"/>
      {eyes}
      {mouth}
      {front_hair_svg}
    </svg>
    """


# ==============================================================================
# 🎮 HALA & RAHUL: ADVENTURE DASH (CHIBI/TEDDY + NAME SHIRTS + LIVE BANTER!)
# ==============================================================================
def render_adventure_dash_game():
    shirt_main, _ = get_rahul_shirt_colors()
    char_mode = "chibi" if st.session_state.char_style.startswith("👫") else "teddy"

    game_template = """
    <!DOCTYPE html>
    <html>
    <head>
      <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
      <style>
        @import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@600;700&display=swap');
        * { box-sizing: border-box; user-select: none; -webkit-user-select: none; }
        body {
          margin: 0;
          padding: 4px;
          background: transparent;
          font-family: 'Quicksand', sans-serif;
          color: #4a2c3a;
          display: flex;
          flex-direction: column;
          align-items: center;
        }
        .wrapper {
          width: 100%;
          max-width: 520px;
          background: rgba(255, 255, 255, 0.92);
          border: 3px solid #ff8fa3;
          border-radius: 22px;
          padding: 12px;
          box-shadow: 0 12px 30px rgba(255, 77, 121, 0.18);
        }
        .rival-bar {
          background: linear-gradient(90deg, #ff4d79, #ff758f);
          color: white;
          border-radius: 14px;
          padding: 8px 12px;
          text-align: center;
          font-size: 13px;
          font-weight: 700;
          margin-bottom: 8px;
          box-shadow: 0 4px 12px rgba(255, 77, 121, 0.25);
        }
        .hud {
          display: flex;
          justify-content: space-between;
          align-items: center;
          background: #fff0f5;
          border: 2px solid #ffc2d1;
          border-radius: 12px;
          padding: 6px 12px;
          margin-bottom: 8px;
          font-size: 13px;
          font-weight: 700;
        }
        .canvas-box {
          position: relative;
          width: 100%;
          border-radius: 16px;
          overflow: hidden;
          border: 3px solid #4a2c3a;
          background: #1b4332;
          touch-action: none;
        }
        canvas {
          display: block;
          width: 100%;
          height: auto;
          cursor: pointer;
        }
        .overlay {
          position: absolute;
          inset: 0;
          background: rgba(26, 20, 40, 0.78);
          color: white;
          display: flex;
          flex-direction: column;
          align-items: center;
          justify-content: center;
          text-align: center;
          padding: 16px;
        }
        .overlay h3 { margin: 0 0 6px 0; font-size: 20px; color: #ffccd5; }
        .overlay p { margin: 4px 0 12px 0; font-size: 13px; line-height: 1.45; max-width: 360px; }
        .btn-main {
          background: linear-gradient(90deg, #ff4d79, #ff758f);
          color: white;
          border: none;
          border-radius: 14px;
          padding: 10px 22px;
          font-family: 'Quicksand', sans-serif;
          font-weight: 700;
          font-size: 15px;
          cursor: pointer;
          box-shadow: 0 4px 12px rgba(255, 77, 121, 0.4);
        }
        .btn-main:active { transform: scale(0.96); }
        .controls {
          display: flex;
          gap: 8px;
          margin-top: 8px;
        }
        .jump-btn {
          flex: 3;
          background: linear-gradient(90deg, #ff5c8a, #ff8fa3);
          color: white;
          border: none;
          border-radius: 14px;
          padding: 12px;
          font-family: 'Quicksand', sans-serif;
          font-weight: 700;
          font-size: 16px;
          cursor: pointer;
          box-shadow: 0 4px 10px rgba(255, 92, 138, 0.3);
          touch-action: manipulation;
        }
        .jump-btn:active { transform: scale(0.97); }
        .mute-btn {
          flex: 1;
          background: #fff0f5;
          color: #4a2c3a;
          border: 2px solid #ffc2d1;
          border-radius: 14px;
          padding: 10px;
          font-family: 'Quicksand', sans-serif;
          font-weight: 700;
          font-size: 13px;
          cursor: pointer;
        }
        .loot-title {
          margin: 12px 0 6px 0;
          font-size: 14px;
          font-weight: 700;
          text-align: center;
          color: #800f2f;
        }
        .chests {
          display: grid;
          grid-template-columns: repeat(3, 1fr);
          gap: 8px;
        }
        .chest {
          background: #fff0f5;
          border: 2px solid #ffc2d1;
          border-radius: 14px;
          padding: 8px 6px;
          text-align: center;
          font-size: 11px;
          font-weight: 700;
          cursor: default;
          transition: transform 0.2s;
        }
        .chest.unlocked {
          background: linear-gradient(180deg, #fff5f8, #ffe5ec);
          border-color: #ff4d79;
          cursor: pointer;
          box-shadow: 0 4px 10px rgba(255, 77, 121, 0.2);
        }
        .chest.unlocked:hover { transform: translateY(-2px); }
        .chest .icon { font-size: 22px; display: block; margin-bottom: 2px; }
        .treasure-reveal {
          display: none;
          margin-top: 8px;
          background: linear-gradient(90deg, #ff758f, #c77dff);
          color: white;
          border-radius: 14px;
          padding: 12px;
          font-size: 12.5px;
          font-weight: 600;
          line-height: 1.5;
          text-align: center;
          box-shadow: 0 6px 14px rgba(199, 125, 255, 0.3);
        }
      </style>
    </head>
    <body>
      <div class="wrapper">
        <div class="rival-bar" id="rivalBar">
          🏆 __YOUR_NAME__'s High Score: __RIVAL_SCORE__ pts &nbsp;|&nbsp; "Bet you can't beat me, sweetheart 😏"
        </div>

        <div class="hud">
          <span id="scoreDisplay">⭐ Score: 0</span>
          <span id="bestDisplay">🏅 Best: 0</span>
          <span id="livesDisplay">❤️❤️❤️</span>
        </div>

        <div class="canvas-box">
          <canvas id="gameCanvas" width="460" height="255"></canvas>
          <div class="overlay" id="overlay">
            <h3 id="overlayTitle">👫 __GIRLFRIEND__ & __YOUR_NAME__: Adventure Dash!</h3>
            <p id="overlayMsg">
              Tap screen, press <b>SPACE</b>, or hit <b>JUMP</b> (supports Double Jump!).<br>
              Watch our <b>live banter</b>, grab <b>🤗 Hug Shields</b> & <b>😘 Kiss Magnets</b>,<br>
              travel through <b>3 Worlds</b> & beat __YOUR_NAME__'s <b>__RIVAL_SCORE__ pts</b>!
            </p>
            <button class="btn-main" id="startBtn">▶️ Start Adventure!</button>
          </div>
        </div>

        <div class="controls">
          <button class="jump-btn" id="jumpBtn">⬆️ JUMP! (Double Jump Ready!)</button>
          <button class="mute-btn" id="muteBtn">🔊 Sound</button>
        </div>

        <div class="loot-title">🎁 Score-Locked Surprise Chests (Tap unlocked chests!)</div>
        <div class="chests">
          <div class="chest" id="chest150">
            <span class="icon">🔒</span>
            150 pts<br>Jungle Badge
          </div>
          <div class="chest" id="chest300">
            <span class="icon">🔒</span>
            300 pts<br>Secret Note
          </div>
          <div class="chest" id="chest500">
            <span class="icon">🔒</span>
            __RIVAL_SCORE__ pts<br>Queen Prize 👑
          </div>
        </div>

        <div class="treasure-reveal" id="treasureReveal"></div>
      </div>

      <script>
        const GIRLFRIEND = "__GIRLFRIEND__";
        const YOUR_NAME = "__YOUR_NAME__";
        const RAHUL_SHIRT = "__RAHUL_SHIRT__";
        const RIVAL_SCORE = __RIVAL_SCORE__;
        const CHAR_MODE = "__CHAR_MODE__";

        const canvas = document.getElementById("gameCanvas");
        const ctx = canvas.getContext("2d");
        const overlay = document.getElementById("overlay");
        const overlayTitle = document.getElementById("overlayTitle");
        const overlayMsg = document.getElementById("overlayMsg");
        const startBtn = document.getElementById("startBtn");
        const jumpBtn = document.getElementById("jumpBtn");
        const muteBtn = document.getElementById("muteBtn");
        const scoreDisplay = document.getElementById("scoreDisplay");
        const bestDisplay = document.getElementById("bestDisplay");
        const livesDisplay = document.getElementById("livesDisplay");
        const rivalBar = document.getElementById("rivalBar");
        const treasureReveal = document.getElementById("treasureReveal");

        let muted = false;
        let audioCtx = null;

        function playTone(freq, dur, type = "sine", vol = 0.08) {
          if (muted) return;
          try {
            if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
            if (audioCtx.state === "suspended") audioCtx.resume();
            const osc = audioCtx.createOscillator();
            const gain = audioCtx.createGain();
            osc.type = type;
            osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
            gain.gain.setValueAtTime(vol, audioCtx.currentTime);
            gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + dur);
            osc.connect(gain);
            gain.connect(audioCtx.destination);
            osc.start();
            osc.stop(audioCtx.currentTime + dur);
          } catch (e) {}
        }

        muteBtn.addEventListener("click", () => {
          muted = !muted;
          muteBtn.innerText = muted ? "🔇 Muted" : "🔊 Sound";
        });

        let bestScore = parseInt(localStorage.getItem("hala_dash_best") || "0", 10);
        bestDisplay.innerText = "🏅 Best: " + bestScore;

        const TREASURES = {
          150: "🥉 <b>JUNGLE SURVIVOR UNLOCKED!</b><br>Official Certificate: " + GIRLFRIEND + " is officially cuter than every star in this game and 100x braver than " + YOUR_NAME + " in a jungle! 🌴💗",
          300: "🥈 <b>RAINY DAY SECRET NOTE UNLOCKED!</b><br>Secret Truth: Even if we ever get caught in pouring rain, I'd still hand you my umbrella, pull you close, and steal a forehead kiss! ☂️😘",
          500: "👑 <b>QUEEN OF THE ADVENTURE — YOU BEAT " + YOUR_NAME.toUpperCase() + "!</b><br>🎉 Screenshot this & claim your <b>GRAND PRIZE:</b> 1 Free Treat of YOUR Choice + 10-Minute Victory Cuddle + Unlimited Bragging Rights! ❤️🏆"
        };

        function updateChests() {
          const milestones = [
            { pts: 150, id: "chest150", icon: "🌴", label: "150 pts<br>Unlocked! ✨" },
            { pts: 300, id: "chest300", icon: "💌", label: "300 pts<br>Unlocked! ✨" },
            { pts: RIVAL_SCORE, id: "chest500", icon: "👑", label: RIVAL_SCORE + " pts<br>BEATEN! 🎉" }
          ];
          milestones.forEach(m => {
            const el = document.getElementById(m.id);
            if (bestScore >= m.pts) {
              el.classList.add("unlocked");
              el.innerHTML = `<span class="icon">${m.icon}</span>${m.label}`;
              el.onclick = () => {
                playTone(660, 0.12);
                setTimeout(() => playTone(880, 0.18), 90);
                treasureReveal.style.display = "block";
                treasureReveal.innerHTML = TREASURES[m.pts === RIVAL_SCORE ? 500 : m.pts];
              };
            }
          });
          if (bestScore >= RIVAL_SCORE) {
            rivalBar.innerHTML = `👑 <b>RECORD BROKEN!</b> ${GIRLFRIEND} (${bestScore} pts) officially beat ${YOUR_NAME}'s ${RIVAL_SCORE} pts!! 🎉`;
            rivalBar.style.background = "linear-gradient(90deg, #9d4edd, #ff4d79)";
          }
        }
        updateChests();

        const GROUND_Y = 212;
        let running = false;
        let score = 0;
        let lives = 3;
        let combo = 0;
        let world = 1;
        let speed = 3.5;
        let frame = 0;
        let invulnTimer = 0;
        let shieldTimer = 0;
        let magnetTimer = 0;
        let bannerText = "";
        let bannerTimer = 0;
        let beatRivalCelebrated = false;

        // Live couple banter state!
        let halaBubble = "";
        let halaBubbleTimer = 0;
        let rahulBubble = "";
        let rahulBubbleTimer = 0;

        const hala = { x: 118, y: GROUND_Y, vy: 0, jumps: 0 };
        const rahul = { x: 52, y: GROUND_Y, vy: 0 };

        let obstacles = [];
        let collectibles = [];
        let particles = [];
        let floatingTexts = [];
        let raindrops = Array.from({ length: 32 }, () => ({
          x: Math.random() * 460,
          y: Math.random() * 255,
          len: 8 + Math.random() * 8
        }));
        let stars = Array.from({ length: 28 }, () => ({
          x: Math.random() * 460,
          y: 12 + Math.random() * 130,
          r: 1 + Math.random() * 1.8,
          phase: Math.random() * Math.PI * 2
        }));

        function showBanner(txt, dur = 110) {
          bannerText = txt;
          bannerTimer = dur;
        }

        function setBanter(who, text, dur = 105) {
          if (who === "hala") {
            halaBubble = text;
            halaBubbleTimer = dur;
          } else {
            rahulBubble = text;
            rahulBubbleTimer = dur;
          }
        }

        function addFloatingText(x, y, text, color = "#ffffff") {
          floatingTexts.push({ x, y, text, color, life: 48 });
        }

        function spawnConfetti(x, y, count = 16) {
          const colors = ["#ff4d79", "#ffccd5", "#fef08a", "#00f5d4", "#c77dff"];
          for (let i = 0; i < count; i++) {
            particles.push({
              x, y,
              vx: (Math.random() - 0.5) * 6,
              vy: (Math.random() - 0.8) * 6,
              color: colors[i % colors.length],
              life: 36 + Math.random() * 20
            });
          }
        }

        function jump() {
          if (!running) return;
          if (hala.jumps < 2) {
            hala.vy = hala.jumps === 0 ? -9.8 : -8.6;
            hala.jumps++;
            playTone(hala.jumps === 1 ? 420 : 560, 0.1, "triangle", 0.08);
            setTimeout(() => {
              if (rahul.y >= GROUND_Y - 2) rahul.vy = -9.0;
            }, 90);
          }
        }

        function startGame() {
          score = 0;
          lives = 3;
          combo = 0;
          world = 1;
          speed = 3.5;
          frame = 0;
          invulnTimer = 0;
          shieldTimer = 0;
          magnetTimer = 0;
          halaBubbleTimer = 0;
          rahulBubbleTimer = 0;
          beatRivalCelebrated = bestScore >= RIVAL_SCORE;
          hala.y = GROUND_Y; hala.vy = 0; hala.jumps = 0;
          rahul.y = GROUND_Y; rahul.vy = 0;
          obstacles = [];
          collectibles = [];
          particles = [];
          floatingTexts = [];
          running = true;
          overlay.style.display = "none";
          showBanner("🌴 World 1: Lost in the Jungle!", 110);
          setBanter("hala", "Let's beat " + RIVAL_SCORE + "! 💪", 110);
          setBanter("rahul", "Careful, don't trip! 😜", 110);
          updateHud();
          playTone(523, 0.12);
          requestAnimationFrame(loop);
        }

        function updateHud() {
          scoreDisplay.innerText = "⭐ Score: " + Math.floor(score);
          if (Math.floor(score) > bestScore) {
            bestScore = Math.floor(score);
            localStorage.setItem("hala_dash_best", String(bestScore));
            bestDisplay.innerText = "🏅 Best: " + bestScore;
            updateChests();
          }
          livesDisplay.innerText = "❤️".repeat(Math.max(0, lives)) + "🖤".repeat(Math.max(0, 3 - lives));
        }

        function drawSpeechBubble(x, y, text, bgColor) {
          ctx.save();
          ctx.font = "bold 10.5px Quicksand, sans-serif";
          const w = ctx.measureText(text).width + 14;
          const h = 20;
          const cx = Math.max(w / 2 + 6, Math.min(454 - w / 2, x));
          const left = cx - w / 2;
          const top = Math.max(6, y - h);

          ctx.fillStyle = bgColor;
          ctx.strokeStyle = "#2d1a10";
          ctx.lineWidth = 1.6;

          ctx.beginPath();
          ctx.moveTo(left + 7, top);
          ctx.lineTo(left + w - 7, top);
          ctx.quadraticCurveTo(left + w, top, left + w, top + 7);
          ctx.lineTo(left + w, top + h - 7);
          ctx.quadraticCurveTo(left + w, top + h, left + w - 7, top + h);
          ctx.lineTo(left + 7, top + h);
          ctx.quadraticCurveTo(left, top + h, left, top + h - 7);
          ctx.lineTo(left, top + 7);
          ctx.quadraticCurveTo(left, top, left + 7, top);
          ctx.closePath();
          ctx.fill();
          ctx.stroke();

          ctx.fillStyle = "#1f2937";
          ctx.textAlign = "center";
          ctx.textBaseline = "middle";
          ctx.fillText(text, cx, top + h / 2 + 0.5);
          ctx.restore();
        }

        function drawCharacter(x, y, isHala, bob) {
          ctx.save();
          ctx.translate(x, y + bob);

          if (invulnTimer > 0 && Math.floor(invulnTimer / 5) % 2 === 0 && isHala) {
            ctx.globalAlpha = 0.45;
          }

          if (shieldTimer > 0) {
            ctx.beginPath();
            ctx.arc(0, -24, 30, 0, Math.PI * 2);
            ctx.fillStyle = "rgba(255, 117, 143, 0.28)";
            ctx.fill();
            ctx.lineWidth = 2.5;
            ctx.strokeStyle = "#ff8fa3";
            ctx.stroke();
          }

          const shirt = isHala ? "#ff758f" : RAHUL_SHIRT;
          const shirtLabel = isHala ? GIRLFRIEND.toUpperCase() : YOUR_NAME.toUpperCase();
          const loveExpr = (shieldTimer > 0 || magnetTimer > 0 || beatRivalCelebrated);
          const hitExpr = (invulnTimer > 35);
          const step = Math.sin(frame * 0.35) * 4;

          if (CHAR_MODE === "chibi") {
            const skin = "#f8d3b8";
            const hair = isHala ? "#2c1810" : "#1f1614";

            // Hala's flowing back hair
            if (isHala) {
              ctx.fillStyle = hair;
              ctx.beginPath();
              ctx.ellipse(0, -26, 16, 18, 0, 0, Math.PI * 2);
              ctx.fill();
            }

            // Running shoes/legs
            ctx.fillStyle = "#334155";
            ctx.beginPath(); ctx.ellipse(-5 + step, -2, 5, 3.5, 0, 0, Math.PI * 2); ctx.fill();
            ctx.beginPath(); ctx.ellipse(5 - step, -2, 5, 3.5, 0, 0, Math.PI * 2); ctx.fill();

            // Shirt / Hoodie Torso (wider so name fits clearly!)
            ctx.fillStyle = shirt;
            ctx.beginPath();
            ctx.ellipse(0, -14, 16.5, 13, 0, 0, Math.PI * 2);
            ctx.fill();

            // Shirt Name Text ("HALA" / "RAHUL")
            ctx.font = "bold 7.2px Quicksand, Arial, sans-serif";
            ctx.textAlign = "center";
            ctx.textBaseline = "middle";
            ctx.lineWidth = 2.2;
            ctx.strokeStyle = "rgba(0,0,0,0.5)";
            ctx.strokeText(shirtLabel, 0, -13);
            ctx.fillStyle = "#ffffff";
            ctx.fillText(shirtLabel, 0, -13);

            // Chibi Head
            ctx.fillStyle = skin;
            ctx.beginPath(); ctx.arc(0, -32, 13.5, 0, Math.PI * 2); ctx.fill();

            // Cheeks
            ctx.fillStyle = "rgba(255, 117, 143, 0.65)";
            ctx.beginPath(); ctx.arc(-8, -29, 2.8, 0, Math.PI * 2); ctx.fill();
            ctx.beginPath(); ctx.arc(8, -29, 2.8, 0, Math.PI * 2); ctx.fill();

            // Expressive Eyes & Mouth
            if (hitExpr) {
              ctx.strokeStyle = "#2d1a10";
              ctx.lineWidth = 1.8;
              ctx.beginPath(); ctx.moveTo(-7, -36); ctx.lineTo(-3, -34); ctx.lineTo(-7, -32); ctx.stroke();
              ctx.beginPath(); ctx.moveTo(7, -36); ctx.lineTo(3, -34); ctx.lineTo(7, -32); ctx.stroke();
              ctx.beginPath(); ctx.arc(0, -27, 2.2, 0, Math.PI * 2); ctx.stroke();
            } else if (loveExpr) {
              ctx.font = "8px sans-serif";
              ctx.fillText("💗", -5, -33);
              ctx.fillText("💗", 5, -33);
              ctx.strokeStyle = "#8d4b3e";
              ctx.lineWidth = 1.6;
              ctx.beginPath(); ctx.arc(0, -29, 3.5, 0.15, Math.PI - 0.15); ctx.stroke();
            } else {
              ctx.fillStyle = "#2d1a10";
              ctx.beginPath(); ctx.arc(-5, -33, 2.1, 0, Math.PI * 2); ctx.fill();
              ctx.beginPath(); ctx.arc(5, -33, 2.1, 0, Math.PI * 2); ctx.fill();
              ctx.fillStyle = "#ffffff";
              ctx.beginPath(); ctx.arc(-5.6, -33.7, 0.8, 0, Math.PI * 2); ctx.fill();
              ctx.beginPath(); ctx.arc(4.4, -33.7, 0.8, 0, Math.PI * 2); ctx.fill();
              ctx.strokeStyle = "#8d4b3e";
              ctx.lineWidth = 1.5;
              ctx.beginPath(); ctx.arc(0, -29, 3, 0.15, Math.PI - 0.15); ctx.stroke();
            }

            // Front Hair + Bow
            ctx.fillStyle = hair;
            ctx.beginPath();
            ctx.arc(0, -35, 13.8, Math.PI, 0);
            ctx.fill();
            if (isHala) {
              ctx.fillStyle = "#ff4d79";
              ctx.beginPath(); ctx.arc(9, -44, 4, 0, Math.PI * 2); ctx.fill();
            }
          } else {
            // Teddy Mode (with HALA / RAHUL on T-shirt!)
            const fur = isHala ? "#e0a97d" : "#c68b59";
            const muzzle = isHala ? "#fae1dd" : "#f3d5b5";

            ctx.fillStyle = fur;
            ctx.beginPath(); ctx.arc(-11, -40, 6, 0, Math.PI * 2); ctx.fill();
            ctx.beginPath(); ctx.arc(11, -40, 6, 0, Math.PI * 2); ctx.fill();
            if (isHala) {
              ctx.fillStyle = "#ff4d79";
              ctx.beginPath(); ctx.arc(10, -44, 4, 0, Math.PI * 2); ctx.fill();
            }

            ctx.fillStyle = fur;
            ctx.beginPath(); ctx.ellipse(-6 + step, -1, 5, 3.5, 0, 0, Math.PI * 2); ctx.fill();
            ctx.beginPath(); ctx.ellipse(6 - step, -1, 5, 3.5, 0, 0, Math.PI * 2); ctx.fill();

            ctx.fillStyle = shirt;
            ctx.beginPath();
            ctx.ellipse(0, -14, 16.5, 13, 0, 0, Math.PI * 2);
            ctx.fill();

            ctx.font = "bold 7.2px Quicksand, Arial, sans-serif";
            ctx.textAlign = "center";
            ctx.textBaseline = "middle";
            ctx.lineWidth = 2.2;
            ctx.strokeStyle = "rgba(0,0,0,0.5)";
            ctx.strokeText(shirtLabel, 0, -13);
            ctx.fillStyle = "#ffffff";
            ctx.fillText(shirtLabel, 0, -13);

            ctx.fillStyle = fur;
            ctx.beginPath(); ctx.arc(0, -31, 13, 0, Math.PI * 2); ctx.fill();
            ctx.fillStyle = muzzle;
            ctx.beginPath(); ctx.ellipse(0, -27, 6.5, 4.5, 0, 0, Math.PI * 2); ctx.fill();

            ctx.fillStyle = "rgba(255, 117, 143, 0.6)";
            ctx.beginPath(); ctx.arc(-8, -28, 2.5, 0, Math.PI * 2); ctx.fill();
            ctx.beginPath(); ctx.arc(8, -28, 2.5, 0, Math.PI * 2); ctx.fill();

            if (loveExpr) {
              ctx.font = "7.5px sans-serif";
              ctx.fillText("💗", -4.5, -33);
              ctx.fillText("💗", 4.5, -33);
            } else {
              ctx.fillStyle = "#2d1a10";
              ctx.beginPath(); ctx.arc(-4.5, -33, 2, 0, Math.PI * 2); ctx.fill();
              ctx.beginPath(); ctx.arc(4.5, -33, 2, 0, Math.PI * 2); ctx.fill();
            }
            ctx.fillStyle = "#2d1a10";
            ctx.beginPath(); ctx.arc(0, -29, 2, 0, Math.PI * 2); ctx.fill();
          }

          ctx.restore();
        }

        function spawnEntities() {
          const obsInterval = world === 1 ? 92 : (world === 2 ? 80 : 72);
          if (frame % obsInterval === 0) {
            let icon = "🦟";
            let y = GROUND_Y - 6;
            if (world === 1) {
              const r = Math.random();
              if (r < 0.4) { icon = "🦟"; y = GROUND_Y - 34; }
              else if (r < 0.75) { icon = "🌵"; y = GROUND_Y - 2; }
              else { icon = "🪵"; y = GROUND_Y - 2; }
            } else if (world === 2) {
              const r = Math.random();
              icon = r < 0.5 ? "⛈️" : "💧";
              y = r < 0.5 ? GROUND_Y - 36 : GROUND_Y - 2;
            } else {
              const r = Math.random();
              icon = r < 0.5 ? "☄️" : "👾";
              y = r < 0.5 ? GROUND_Y - 38 : GROUND_Y - 4;
            }
            obstacles.push({ x: 480, y, icon, hit: false });
          }

          if (frame % 42 === 18) {
            const pRoll = Math.random();
            let item = { x: 480, y: GROUND_Y - 12 - Math.random() * 68, icon: "💗", pts: 10, word: "Cutie! +10", kind: "pts" };
            if (pRoll < 0.08) {
              item = { x: 480, y: GROUND_Y - 52, icon: "🤗", pts: 20, word: "Hug Shield! 🤗", kind: "shield" };
            } else if (pRoll < 0.15) {
              item = { x: 480, y: GROUND_Y - 58, icon: "😘", pts: 20, word: "Kiss Magnet! 😘", kind: "magnet" };
            } else if (pRoll < 0.21) {
              item = { x: 480, y: GROUND_Y - 46, icon: "🍫", pts: 25, word: "Snack Boost! 🍫", kind: "snack" };
            } else if (world === 1) {
              const choices = [
                { icon: "💗", pts: 10, word: "Love! +10" },
                { icon: "🧭", pts: 15, word: "Compass! +15" },
                { icon: "🍌", pts: 15, word: "Yum! +15" }
              ];
              Object.assign(item, choices[Math.floor(Math.random() * choices.length)]);
            } else if (world === 2) {
              const choices = [
                { icon: "☂️", pts: 20, word: "Cozy! +20" },
                { icon: "☕", pts: 20, word: "Warm! +20" },
                { icon: "💗", pts: 15, word: "Mwah! +15" }
              ];
              Object.assign(item, choices[Math.floor(Math.random() * choices.length)]);
            } else {
              const choices = [
                { icon: "🌟", pts: 30, word: "Starlight! +30" },
                { icon: "💛", pts: 35, word: "Golden! +35" },
                { icon: "💖", pts: 25, word: "2x Magic! +25" }
              ];
              Object.assign(item, choices[Math.floor(Math.random() * choices.length)]);
            }
            collectibles.push(item);
          }
        }

        function drawBackground() {
          const grad = ctx.createLinearGradient(0, 0, 0, 255);
          if (world === 1) {
            grad.addColorStop(0, "#1b4332");
            grad.addColorStop(1, "#52b788");
          } else if (world === 2) {
            grad.addColorStop(0, "#0f172a");
            grad.addColorStop(1, "#334155");
          } else {
            grad.addColorStop(0, "#1a103d");
            grad.addColorStop(1, "#5b21b6");
          }
          ctx.fillStyle = grad;
          ctx.fillRect(0, 0, 460, 255);

          if (world === 1) {
            ctx.font = "34px sans-serif";
            for (let i = 0; i < 4; i++) {
              const tx = ((i * 140 - (frame * 1.2)) % 560 + 560) % 560 - 40;
              ctx.fillText("🌴", tx, 206);
            }
          } else if (world === 2) {
            ctx.strokeStyle = "rgba(148, 197, 255, 0.55)";
            ctx.lineWidth = 1.5;
            raindrops.forEach(r => {
              r.x -= 1.8;
              r.y += 5.5;
              if (r.y > 212) { r.y = -10; r.x = Math.random() * 480; }
              ctx.beginPath();
              ctx.moveTo(r.x, r.y);
              ctx.lineTo(r.x - 3, r.y + r.len);
              ctx.stroke();
            });
          } else {
            ctx.font = "26px sans-serif";
            ctx.fillText("🌙", 390, 44);
            stars.forEach(s => {
              const alpha = 0.4 + 0.6 * Math.abs(Math.sin(frame * 0.05 + s.phase));
              ctx.fillStyle = `rgba(255, 245, 180, ${alpha})`;
              ctx.beginPath();
              ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
              ctx.fill();
            });
          }

          ctx.fillStyle = world === 1 ? "#2d6a4f" : (world === 2 ? "#1e293b" : "#3b0764");
          ctx.fillRect(0, GROUND_Y, 460, 45);
          ctx.fillStyle = world === 1 ? "#95d5b2" : (world === 2 ? "#60a5fa" : "#f472b6");
          ctx.fillRect(0, GROUND_Y, 460, 4);
        }

        function triggerGameOver() {
          running = false;
          playTone(220, 0.18, "sawtooth", 0.07);
          setTimeout(() => playTone(165, 0.28, "sawtooth", 0.07), 150);

          const funnyLines = [
            `Ouch! Mosquito 1, ${GIRLFRIEND} 0 😂 Try again, I got your back!`,
            `Tripped over an obstacle! Good thing ${YOUR_NAME} was right there to catch you 💕`,
            `Even in chaos, you still look adorable running! Ready for another round? 🥰`,
            `That cloud was just jealous of your smile ⛈️😂 Let's beat ${RIVAL_SCORE} pts!`
          ];
          const chosenLine = funnyLines[Math.floor(Math.random() * funnyLines.length)];
          const finalScore = Math.floor(score);

          overlayTitle.innerText = finalScore >= RIVAL_SCORE
            ? `👑 AMAZING RUN, ${GIRLFRIEND.toUpperCase()}!!`
            : `👫 Oops! Run Finished!`;
          overlayMsg.innerHTML =
            `<b>Score: ${finalScore} pts</b> &nbsp;|&nbsp; <b>Best: ${bestScore} pts</b><br><br>` +
            `${chosenLine}<br>` +
            (bestScore >= 150 ? `<br>✨ <i>Check your unlocked Surprise Chests below!</i>` : `<br>✨ <i>Reach 150 pts to unlock your first Surprise Chest!</i>`);
          startBtn.innerText = "🔄 Play Again!";
          overlay.style.display = "flex";
        }

        function loop() {
          if (!running) return;
          frame++;

          const newWorld = score < 150 ? 1 : (score < 350 ? 2 : 3);
          if (newWorld !== world) {
            world = newWorld;
            playTone(659, 0.12);
            setTimeout(() => playTone(880, 0.2), 110);
            spawnConfetti(230, 80, 22);
            showBanner(world === 2 ? "🌧️ World 2: Rainy Night Dash!" : "🌙 World 3: Starlight Paradise!", 120);
            if (world === 2) {
              setBanter("rahul", "Take my umbrella! ☂️", 120);
            } else {
              setBanter("hala", "Whoa, stars!! ✨", 120);
            }
          }
          speed = world === 1 ? 3.5 : (world === 2 ? 4.3 : 5.0);

          if (!beatRivalCelebrated && score >= RIVAL_SCORE) {
            beatRivalCelebrated = true;
            spawnConfetti(230, 70, 35);
            showBanner(`👑 YOU BEAT ${YOUR_NAME.toUpperCase()}'S ${RIVAL_SCORE} PTS!!`, 140);
            setBanter("hala", "Told you I'd win!! 😌👑", 140);
            setBanter("rahul", "Okay boss, you win! 🙇‍♂️💗", 140);
            playTone(784, 0.15);
            setTimeout(() => playTone(1046, 0.3), 120);
          }

          hala.vy += 0.52;
          hala.y += hala.vy;
          if (hala.y >= GROUND_Y) { hala.y = GROUND_Y; hala.vy = 0; hala.jumps = 0; }

          rahul.vy += 0.52;
          rahul.y += rahul.vy;
          if (rahul.y >= GROUND_Y) { rahul.y = GROUND_Y; rahul.vy = 0; }

          if (invulnTimer > 0) invulnTimer--;
          if (shieldTimer > 0) shieldTimer--;
          if (magnetTimer > 0) magnetTimer--;
          if (bannerTimer > 0) bannerTimer--;
          if (halaBubbleTimer > 0) halaBubbleTimer--;
          if (rahulBubbleTimer > 0) rahulBubbleTimer--;

          spawnEntities();
          drawBackground();

          ctx.font = "22px sans-serif";
          ctx.textAlign = "center";
          ctx.textBaseline = "middle";
          for (let i = collectibles.length - 1; i >= 0; i--) {
            const c = collectibles[i];
            c.x -= speed;

            if (magnetTimer > 0 && Math.abs(c.x - hala.x) < 160) {
              c.x += (hala.x - c.x) * 0.14;
              c.y += ((hala.y - 20) - c.y) * 0.14;
            }

            ctx.fillText(c.icon, c.x, c.y);

            const dx = c.x - hala.x;
            const dy = c.y - (hala.y - 20);
            if (dx * dx + dy * dy < 720) {
              combo++;
              const bonus = combo >= 5 ? 5 : 0;
              score += c.pts + bonus;
              playTone(620 + Math.min(combo * 30, 300), 0.08, "sine", 0.07);
              addFloatingText(hala.x, hala.y - 46, c.word, "#fef08a");

              if (c.kind === "shield") {
                shieldTimer = 330;
                showBanner("🤗 HUG SHIELD ACTIVATED!", 90);
                setBanter("rahul", "Bodyguard mode ON! 💪", 110);
                setBanter("hala", "My hero! 🥰", 110);
                spawnConfetti(hala.x, hala.y - 24, 14);
              } else if (c.kind === "magnet") {
                magnetTimer = 360;
                showBanner("😘 KISS MAGNET ACTIVATED!", 90);
                setBanter("hala", "Come here stars! ✨", 100);
                setBanter("rahul", "*Blushes* 😳💗", 100);
              } else if (c.kind === "snack") {
                setBanter("rahul", "Save a bite for me!! 🍫", 110);
                if (lives < 3) {
                  lives++;
                  addFloatingText(rahul.x, rahul.y - 54, YOUR_NAME + " shared snacks! +1 ❤️", "#ffccd5");
                } else {
                  score += 35;
                }
              }

              if (combo === 5) showBanner("🔥 5x COMBO! CUTENESS OVERLOAD!", 80);
              if (combo === 10) showBanner("👑 10x COMBO! UNSTOPPABLE QUEEN!", 90);

              collectibles.splice(i, 1);
              updateHud();
              continue;
            }
            if (c.x < -30) {
              if (c.kind === "pts") combo = 0;
              collectibles.splice(i, 1);
            }
          }

          ctx.font = "26px sans-serif";
          for (let i = obstacles.length - 1; i >= 0; i--) {
            const o = obstacles[i];
            o.x -= speed;
            ctx.fillText(o.icon, o.x, o.y - 10);

            const dx = o.x - hala.x;
            const dy = (o.y - 12) - (hala.y - 18);
            if (!o.hit && Math.abs(dx) < 20 && Math.abs(dy) < 20) {
              o.hit = true;
              if (shieldTimer > 0) {
                score += 15;
                spawnConfetti(o.x, o.y - 12, 10);
                addFloatingText(o.x, o.y - 30, "Hug Smash! +15", "#ff8fa3");
                playTone(760, 0.08);
                obstacles.splice(i, 1);
                updateHud();
                continue;
              } else if (invulnTimer === 0) {
                lives--;
                combo = 0;
                invulnTimer = 70;
                playTone(190, 0.14, "sawtooth", 0.08);
                setBanter("hala", YOUR_NAME + " help!! 😣", 90);
                setBanter("rahul", "Gotcha! Watch out! 💕", 90);
                addFloatingText(hala.x, hala.y - 48, "Ouch! 😣", "#fca5a5");
                updateHud();
                if (lives <= 0) {
                  triggerGameOver();
                  return;
                }
              }
            }
            if (o.x < -35) obstacles.splice(i, 1);
          }

          const bob = Math.sin(frame * 0.3) * 1.8;
          drawCharacter(rahul.x, rahul.y, false, bob);
          drawCharacter(hala.x, hala.y, true, -bob);

          // Live Speech Bubbles (staggered vertically so they never clash)
          if (rahulBubbleTimer > 0) {
            drawSpeechBubble(rahul.x, rahul.y - 74 + bob, rahulBubble, "#fef08a");
          }
          if (halaBubbleTimer > 0) {
            drawSpeechBubble(hala.x + 28, hala.y - 52 - bob, halaBubble, "#ffe5ec");
          }

          ctx.textAlign = "left";
          ctx.font = "bold 11px Quicksand, sans-serif";
          if (shieldTimer > 0) {
            ctx.fillStyle = "rgba(255, 77, 121, 0.85)";
            ctx.fillRect(10, 10, 120, 20);
            ctx.fillStyle = "#fff";
            ctx.fillText("🤗 Hug Shield: " + Math.ceil(shieldTimer / 60) + "s", 16, 21);
          }
          if (magnetTimer > 0) {
            ctx.fillStyle = "rgba(157, 78, 221, 0.85)";
            ctx.fillRect(10, shieldTimer > 0 ? 34 : 10, 125, 20);
            ctx.fillStyle = "#fff";
            ctx.fillText("😘 Kiss Magnet: " + Math.ceil(magnetTimer / 60) + "s", 16, shieldTimer > 0 ? 45 : 21);
          }

          if (bannerTimer > 0) {
            ctx.textAlign = "center";
            ctx.font = "bold 14px Quicksand, sans-serif";
            ctx.fillStyle = "rgba(0, 0, 0, 0.58)";
            ctx.fillRect(70, 14, 320, 28);
            ctx.fillStyle = "#fef08a";
            ctx.fillText(bannerText, 230, 29);
          }

          for (let i = particles.length - 1; i >= 0; i--) {
            const p = particles[i];
            p.x += p.vx; p.y += p.vy; p.vy += 0.2; p.life--;
            ctx.fillStyle = p.color;
            ctx.fillRect(p.x, p.y, 4, 4);
            if (p.life <= 0) particles.splice(i, 1);
          }
          ctx.textAlign = "center";
          ctx.font = "bold 13px Quicksand, sans-serif";
          for (let i = floatingTexts.length - 1; i >= 0; i--) {
            const ft = floatingTexts[i];
            ft.y -= 1.1; ft.life--;
            ctx.fillStyle = ft.color;
            ctx.fillText(ft.text, ft.x, ft.y);
            if (ft.life <= 0) floatingTexts.splice(i, 1);
          }

          if (frame % 15 === 0) {
            score += 1;
            updateHud();
          }

          requestAnimationFrame(loop);
        }

        drawBackground();
        drawCharacter(rahul.x, rahul.y, false, 0);
        drawCharacter(hala.x, hala.y, true, 0);

        startBtn.addEventListener("click", startGame);
        canvas.addEventListener("mousedown", jump);
        canvas.addEventListener("touchstart", (e) => { e.preventDefault(); jump(); }, { passive: false });
        jumpBtn.addEventListener("mousedown", jump);
        jumpBtn.addEventListener("touchstart", (e) => { e.preventDefault(); jump(); }, { passive: false });
        window.addEventListener("keydown", (e) => {
          if (e.repeat) return;
          if (e.code === "Space" || e.code === "ArrowUp" || e.code === "KeyW") {
            e.preventDefault();
            if (!running && overlay.style.display !== "none") startGame();
            else jump();
          }
        });
      </script>
    </body>
    </html>
    """

    rendered_html = (
        game_template
        .replace("__GIRLFRIEND__", GIRLFRIEND_NAME)
        .replace("__YOUR_NAME__", YOUR_NAME)
        .replace("__RAHUL_SHIRT__", shirt_main)
        .replace("__RIVAL_SCORE__", str(RAHUL_HIGH_SCORE))
        .replace("__CHAR_MODE__", char_mode)
    )
    components.html(rendered_html, height=730, scrolling=True)


def render_jungle_arcade_scene(stage: int, fire_lit: bool = False):
    shirt_main, shirt_accent = get_rahul_shirt_colors()
    rahul_char = get_character_svg(is_hala=False, shirt=shirt_main, accent=shirt_accent, sad=(stage == 2), love_eyes=(stage >= 4))
    hala_char = get_character_svg(is_hala=True, shirt="#ff758f", accent="#e63963", sad=(stage == 2), love_eyes=(stage >= 4))

    arcade_css = """
    <style>
      body {
        margin: 0;
        display: flex;
        justify-content: center;
        align-items: center;
        background: transparent;
        font-family: 'Courier New', monospace;
        overflow: hidden;
      }
      .cabinet {
        width: 100%;
        max-width: 450px;
        height: 270px;
        border-radius: 18px;
        border: 4px solid #00f5d4;
        position: relative;
        overflow: hidden;
        box-shadow: 0 0 22px rgba(0, 245, 212, 0.3);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: space-between;
        padding: 10px 0 12px 0;
        box-sizing: border-box;
      }
      .topbar {
        width: 92%;
        display: flex;
        justify-content: space-between;
        font-size: 11px;
        font-weight: 700;
        color: #fef08a;
        text-shadow: 1px 1px 0 #000;
        z-index: 5;
      }
      .ground {
        position: absolute;
        bottom: 0;
        width: 100%;
        height: 36px;
        background: #1b4332;
        border-top: 3px solid #40916c;
        z-index: 1;
      }
      @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-6px); }
      }
      @keyframes shake {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-4px); }
        75% { transform: translateX(4px); }
      }
      @keyframes floatUp {
        0% { transform: translateY(10px) scale(0.7); opacity: 0; }
        30% { opacity: 1; }
        100% { transform: translateY(-110px) scale(1.25); opacity: 0; }
      }
      @keyframes flicker {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.14); }
      }
      .heart {
        position: absolute;
        font-size: 18px;
        animation: floatUp 2.6s infinite ease-in;
        z-index: 6;
      }
      .bubble {
        background: white;
        color: #111827;
        padding: 4px 8px;
        border-radius: 10px;
        font-size: 10px;
        font-weight: 700;
        border: 2px solid #111827;
        margin-bottom: -4px;
      }
    </style>
    """

    trees_bg = """
    <div style="position:absolute; top:26px; left:6px; font-size:38px; opacity:0.85;">🌴</div>
    <div style="position:absolute; top:32px; right:8px; font-size:40px; opacity:0.85;">🌴</div>
    <div style="position:absolute; bottom:26px; left:18px; font-size:26px; z-index:2;">🌿</div>
    <div style="position:absolute; bottom:26px; right:18px; font-size:26px; z-index:2;">🌿</div>
    """

    if stage == 1:
        bg = "linear-gradient(180deg, #1b4332 0%, #2d6a4f 70%, #1b4332 100%)"
        center = f"""
        <div style="z-index:4; display:flex; align-items:flex-end; gap:18px; animation: bounce 1.8s infinite;">
          <div style="display:flex; flex-direction:column; align-items:center;">
            <div class="bubble">Where are we?! 🧭❓</div>
            {rahul_char}
          </div>
          <div style="display:flex; flex-direction:column; align-items:center;">
            <div class="bubble">Did you lose the path?! 🌴</div>
            {hala_char}
          </div>
        </div>
        """
        banner = "STAGE 1: LOST IN THE JUNGLE!"

    elif stage == 2:
        bg = "linear-gradient(180deg, #3b1d2a 0%, #1f2937 80%)"
        center = f"""
        <div style="z-index:4; display:flex; align-items:flex-end; gap:10px; animation: shake 0.6s infinite;">
          <div style="display:flex; flex-direction:column; align-items:center;">
            <div class="bubble" style="background:#fef08a;">Left was RIGHT! 💢</div>
            {rahul_char}
          </div>
          <div style="font-size:28px; margin-bottom:54px;">⚡</div>
          <div style="display:flex; flex-direction:column; align-items:center;">
            <div class="bubble" style="background:#fbcfe8;">You held it upside down! 😤</div>
            {hala_char}
          </div>
        </div>
        """
        banner = "STAGE 2: CUTE ARGUMENT IN PROGRESS!"

    elif stage == 3:
        bg = "linear-gradient(180deg, #0f172a 0%, #1b4332 85%)"
        fire_html = '<div style="font-size:38px; animation: flicker 0.7s infinite; margin-bottom:8px;">🔥</div>' if fire_lit else '<div style="font-size:26px; margin-bottom:16px;">🔦❓</div>'
        center = f"""
        <div style="z-index:4; display:flex; align-items:flex-end; gap:4px; animation: bounce 2s infinite;">
          <div>{rahul_char}</div>
          {fire_html}
          <div>{hala_char}</div>
        </div>
        """
        banner = "STAGE 3: CO-OP SURVIVAL MODE!"

    elif stage == 4:
        bg = "linear-gradient(180deg, #0f172a 0%, #311042 75%, #1b4332 100%)"
        center = f"""
        <div style="position:absolute; top:38px; color:#fbcfe8; font-size:12px; font-weight:700;">✨ Under the Jungle Stars ✨</div>
        <div style="z-index:4; display:flex; align-items:flex-end; animation: bounce 2s infinite;">
          <div style="margin-right:-14px;">{rahul_char}</div>
          <div style="font-size:34px; animation: flicker 0.8s infinite; z-index:5;">🔥</div>
          <div style="margin-left:-14px;">{hala_char}</div>
        </div>
        """
        banner = "STAGE 4: CAMPFIRE PEACE & LOVE"

    else:
        bg = "linear-gradient(135deg, #ff4d79 0%, #7b2cbf 50%, #2d6a4f 100%)"
        hearts = "".join(
            f'<div class="heart" style="left:{10 + i*14}%; bottom:24px; animation-delay:{i*0.35}s;">{"💖" if i%2==0 else "❤️"}</div>'
            for i in range(6)
        )
        center = f"""
        {hearts}
        <div style="z-index:5; background:rgba(0,0,0,0.55); color:#fef08a; padding:4px 12px; border-radius:10px; font-size:13px; font-weight:700; margin-top:4px;">
          🏆 SURVIVED & FELL IN LOVE! 🏆
        </div>
        <div style="z-index:4; display:flex; align-items:flex-end; animation: bounce 1.2s infinite;">
          <div style="margin-right:-24px; z-index:3;">{rahul_char}</div>
          <div style="margin-left:-24px;">{hala_char}</div>
        </div>
        """
        banner = "HIGH SCORE: INFINITE LOVE!"

    html = f"""
    {arcade_css}
    <div class="cabinet" style="background: {bg};">
      <div class="topbar">
        <span>P1: {GIRLFRIEND_NAME.upper()}</span>
        <span>{banner}</span>
        <span>P2: {YOUR_NAME.upper()}</span>
      </div>
      {trees_bg}
      {center}
      <div class="ground"></div>
    </div>
    """
    components.html(html, height=280)


def render_story_surprise_animation(night_mode=True):
    shirt_main, shirt_accent = get_rahul_shirt_colors()
    rahul_char = get_character_svg(is_hala=False, shirt=shirt_main, accent=shirt_accent, love_eyes=True)
    hala_char = get_character_svg(is_hala=True, shirt="#ff758f", accent="#e63963", love_eyes=True)

    stars_html = "".join(
        f'<div style="position:absolute; top:{10 + (i*19)%60}px; left:{8 + i*11}%; font-size:14px; animation: twinkle {1.4 + (i%3)*0.5}s infinite;">{"✨" if night_mode else "🌸"}</div>'
        for i in range(8)
    )
    hearts_html = "".join(
        f'<div class="heart" style="left:{15 + i*14}%; bottom:10px; animation-delay:{i*0.45}s;">{"💖" if i%2==0 else "💗"}</div>'
        for i in range(6)
    )

    stage_bg = (
        "linear-gradient(180deg, #1b1464 0%, #5b247a 60%, #ff758f 100%)"
        if night_mode
        else "linear-gradient(180deg, #ffd6e0 0%, #ff8fa3 100%)"
    )
    top_label = "Wish Granted Under the Stars ✨" if night_mode else f"Sending Endless Smiles to {GIRLFRIEND_NAME} 🌸"
    bottom_label = f"Always missing you, {GIRLFRIEND_NAME} 💗" if night_mode else f"You mean the world to me, {GIRLFRIEND_NAME} 💖"
    sky_icon = "🌙" if night_mode else "☀️"

    html = f"""
    <style>
      body {{
        margin: 0;
        display: flex;
        justify-content: center;
        align-items: center;
        background: transparent;
        font-family: 'Quicksand', sans-serif;
        overflow: hidden;
      }}
      .stage {{
        width: 100%;
        max-width: 440px;
        height: 255px;
        border-radius: 22px;
        position: relative;
        overflow: hidden;
        background: {stage_bg};
        box-shadow: 0 10px 28px rgba(255, 92, 138, 0.25);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
      }}
      @keyframes floatUp {{
        0% {{ transform: translateY(20px) scale(0.7); opacity: 0; }}
        30% {{ opacity: 1; }}
        100% {{ transform: translateY(-130px) scale(1.25); opacity: 0; }}
      }}
      @keyframes twinkle {{
        0%, 100% {{ opacity: 0.3; transform: scale(0.8); }}
        50% {{ opacity: 1; transform: scale(1.25); }}
      }}
      @keyframes gentleBounce {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-7px); }}
      }}
      .heart {{
        position: absolute;
        font-size: 20px;
        animation: floatUp 3s infinite ease-in;
        pointer-events: none;
      }}
    </style>
    <div class="stage">
      {stars_html}
      {hearts_html}
      <div style="position:absolute; top:14px; right:24px; font-size:32px;">{sky_icon}</div>
      <div style="position:absolute; top:18px; color:#ffffff; font-weight:700; font-size:14px; text-shadow:0 2px 6px rgba(0,0,0,0.2);">
        {top_label}
      </div>
      <div style="display:flex; align-items:center; animation: gentleBounce 1.8s infinite; margin-top:26px;">
        <div style="margin-right:-24px; z-index:2;">{rahul_char}</div>
        <div style="font-size:26px; z-index:3; margin:0 -8px;">💌</div>
        <div style="margin-left:-24px;">{hala_char}</div>
      </div>
      <div style="color:white; font-weight:700; font-size:13px; text-shadow:0 2px 4px rgba(0,0,0,0.25);">
        {bottom_label}
      </div>
    </div>
    """
    components.html(html, height=265)


def render_hug_animation(hug_id: str):
    shirt_main, shirt_accent = get_rahul_shirt_colors()

    common_css = """
    <style>
      body {
        margin: 0;
        display: flex;
        justify-content: center;
        align-items: center;
        background: transparent;
        font-family: 'Quicksand', sans-serif;
        overflow: hidden;
      }
      .stage {
        width: 100%;
        max-width: 440px;
        height: 255px;
        border-radius: 22px;
        position: relative;
        overflow: hidden;
        box-shadow: 0 10px 25px rgba(255, 92, 138, 0.18);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
      }
      @keyframes floatUp {
        0% { transform: translateY(20px) scale(0.7); opacity: 0; }
        30% { opacity: 1; }
        100% { transform: translateY(-130px) scale(1.25); opacity: 0; }
      }
      @keyframes openArms {
        0%, 100% { transform: scale(1) rotate(0deg); }
        50% { transform: scale(1.08) rotate(-2deg); }
      }
      @keyframes gentleBounce {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-7px); }
      }
      @keyframes squeezePulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.09); }
      }
      @keyframes runLeft {
        0% { transform: translateX(-85px); }
        100% { transform: translateX(-14px); }
      }
      @keyframes runRight {
        0% { transform: translateX(85px); }
        100% { transform: translateX(14px); }
      }
      @keyframes approachKiss {
        0% { transform: translateX(-60px); }
        60% { transform: translateX(-12px); }
        80% { transform: translateX(-8px) rotate(6deg); }
        100% { transform: translateX(-12px) rotate(0deg); }
      }
      @keyframes kissPop {
        0%, 50% { opacity: 0; transform: scale(0.3); }
        75% { opacity: 1; transform: scale(1.3); }
        100% { opacity: 0; transform: scale(1.6) translateY(-18px); }
      }
      @keyframes rainFall {
        0% { transform: translateY(-30px); opacity: 0.9; }
        100% { transform: translateY(260px); opacity: 0; }
      }
      @keyframes twinkle {
        0%, 100% { opacity: 0.3; transform: scale(0.8); }
        50% { opacity: 1; transform: scale(1.2); }
      }
      .heart {
        position: absolute;
        font-size: 20px;
        animation: floatUp 3s infinite ease-in;
        pointer-events: none;
      }
      .raindrop {
        position: absolute;
        width: 3px;
        height: 16px;
        background: #74b9ff;
        border-radius: 4px;
        animation: rainFall 1.1s linear infinite;
      }
    </style>
    """

    rahul_char = get_character_svg(is_hala=False, shirt=shirt_main, accent=shirt_accent)
    hala_char = get_character_svg(is_hala=True, shirt="#ff758f", accent="#e63963")

    hearts_html = "".join(
        f'<div class="heart" style="left:{10 + i*12}%; bottom:10px; animation-delay:{i*0.4}s;">{"💗" if i%2==0 else "💖"}</div>'
        for i in range(8)
    )

    if hug_id == "miss_you":
        rahul_open = get_character_svg(is_hala=False, shirt=shirt_main, accent=shirt_accent, open_arms=True, love_eyes=True)
        html = f"""
        {common_css}
        <div class="stage" style="background: linear-gradient(180deg, #ffe5ec, #ffc2d1);">
          {hearts_html}
          <div style="animation: openArms 1.8s infinite ease-in-out;">
            {rahul_open}
          </div>
          <div style="color:#800f2f; font-weight:700; font-size:14px;">Arms wide open for you, {GIRLFRIEND_NAME} 🤗</div>
        </div>
        """
        components.html(html, height=265)

    elif hug_id == "never_ending":
        html = f"""
        {common_css}
        <div class="stage" style="background: linear-gradient(180deg, #fff0f3, #ffccd5);">
          {hearts_html}
          <div id="timer" style="position:absolute; top:12px; background:#ff4d79; color:white; padding:4px 14px; border-radius:20px; font-weight:700; font-size:13px;">
            Hugging for: 00:00 ♾️
          </div>
          <div style="display:flex; align-items:center; animation: squeezePulse 1.5s infinite ease-in-out; margin-top:16px;">
            <div style="margin-right:-28px; z-index:2;">{rahul_char}</div>
            <div style="margin-left:-28px;">{hala_char}</div>
          </div>
          <button id="runawayBtn" style="position:absolute; bottom:12px; padding:6px 14px; border-radius:14px; border:none; background:#fff; color:#ff4d79; font-weight:700; cursor:pointer; box-shadow:0 3px 8px rgba(0,0,0,0.12);">
            Release Hug ❌
          </button>
        </div>
        <script>
          let sec = 0;
          setInterval(() => {{
            sec++;
            let m = String(Math.floor(sec/60)).padStart(2,'0');
            let s = String(sec%60).padStart(2,'0');
            document.getElementById('timer').innerText = `Hugging for: ${{m}}:${{s}} ♾️`;
          }}, 1000);

          const btn = document.getElementById('runawayBtn');
          function dodge() {{
            const x = Math.random() * 240 + 20;
            const y = Math.random() * 170 + 35;
            btn.style.left = x + 'px';
            btn.style.top = y + 'px';
            btn.style.bottom = 'auto';
            btn.innerText = "Nice try! No escape 😜";
          }}
          btn.addEventListener('mouseover', dodge);
          btn.addEventListener('touchstart', (e) => {{ e.preventDefault(); dodge(); }});
          btn.addEventListener('click', dodge);
        </script>
        """
        components.html(html, height=265)

    elif hug_id == "forehead_kiss":
        html = f"""
        {common_css}
        <div class="stage" style="background: linear-gradient(180deg, #fff5f8, #ffd6e0);">
          {hearts_html}
          <div style="display:flex; align-items:center; justify-content:center; margin-top:20px;">
            <div style="animation: approachKiss 3s infinite ease-in-out; margin-right:-24px; z-index:2;">{rahul_char}</div>
            <div style="position:relative;">
              <div style="position:absolute; top:-8px; left:24px; font-size:24px; animation: kissPop 3s infinite;">💋✨</div>
              {hala_char}
            </div>
          </div>
          <div style="color:#800f2f; font-weight:700; font-size:14px;">*Mwah!* Soft forehead kiss 😘</div>
        </div>
        """
        components.html(html, height=265)

    elif hug_id == "tightest":
        power = st.session_state.squeeze_power
        if power >= 100:
            rahul_love = get_character_svg(is_hala=False, shirt=shirt_main, accent=shirt_accent, love_eyes=True)
            hala_love = get_character_svg(is_hala=True, shirt="#ff758f", accent="#e63963", love_eyes=True)
            html = f"""
            {common_css}
            <div class="stage" style="background: radial-gradient(circle, #ffccd5, #ff758f);">
              {hearts_html}
              <div style="position:absolute; top:14px; font-size:24px;">💥❤️💖💗💥</div>
              <div style="display:flex; align-items:center; animation: squeezePulse 0.7s infinite;">
                <div style="animation: runLeft 0.8s forwards; z-index:2;">{rahul_love}</div>
                <div style="animation: runRight 0.8s forwards;">{hala_love}</div>
              </div>
              <div style="color:white; font-weight:700; font-size:15px; text-shadow:0 2px 4px rgba(0,0,0,0.2);">
                MAXIMUM HUG POWER REACHED! ({power}%) 🥰
              </div>
            </div>
            """
        else:
            html = f"""
            {common_css}
            <div class="stage" style="background: linear-gradient(180deg, #fff0f3, #ffe5ec);">
              <div style="display:flex; align-items:center; justify-content:space-between; width:80%;">
                <div>{rahul_char}</div>
                <div style="font-size:28px; animation: gentleBounce 1s infinite;">⚡💗⚡</div>
                <div>{hala_char}</div>
              </div>
              <div style="color:#a4133c; font-weight:700; font-size:14px;">
                Tap "SQUEEZE HARDER!" below to bring them together! ({power}%)
              </div>
            </div>
            """
        components.html(html, height=265)

    elif hug_id == "bad_day":
        if not st.session_state.umbrella_called:
            sad_hala = get_character_svg(is_hala=True, shirt="#ff758f", accent="#e63963", sad=True)
            rain_html = "".join(
                f'<div class="raindrop" style="left:{5 + i*6}%; animation-delay:{(i%5)*0.22}s;"></div>'
                for i in range(16)
            )
            html = f"""
            {common_css}
            <div class="stage" style="background: linear-gradient(180deg, #636e72, #b2bec3);">
              {rain_html}
              <div style="animation: gentleBounce 2s infinite;">{sad_hala}</div>
              <div style="color:white; font-weight:700; font-size:14px;">It's raining... Call {YOUR_NAME}! 🌧️</div>
            </div>
            """
        else:
            html = f"""
            {common_css}
            <div class="stage" style="background: linear-gradient(180deg, #ffe5ec, #ffb3c6);">
              {hearts_html}
              <div style="font-size:44px; margin-bottom:-24px; z-index:3;">☂️</div>
              <div style="display:flex; align-items:center; animation: gentleBounce 1.8s infinite;">
                <div style="margin-right:-24px; z-index:2;">{rahul_char}</div>
                <div style="margin-left:-24px;">{hala_char}</div>
              </div>
              <div style="color:#800f2f; font-weight:700; font-size:14px;">Rain turned into pink hearts just for you 💕</div>
            </div>
            """
        components.html(html, height=265)

    elif hug_id == "surprise":
        if not st.session_state.gift_opened:
            html = f"""
            {common_css}
            <div class="stage" style="background: linear-gradient(180deg, #fff0f5, #ffd6e0);">
              <div style="font-size:88px; animation: squeezePulse 1.1s infinite;">🎁</div>
              <div style="color:#c9184a; font-weight:700; font-size:15px;">Special Delivery for {GIRLFRIEND_NAME}! Click OPEN below ✨</div>
            </div>
            """
            components.html(html, height=265)
        else:
            html = f"""
            {common_css}
            <div class="stage" style="background: linear-gradient(180deg, #ffe5ec, #ffccd5); height:305px;">
              {hearts_html}
              <div style="display:flex; align-items:center; animation: gentleBounce 1.5s infinite; margin-top:-6px;">
                <div style="margin-right:-24px; z-index:2;">{rahul_char}</div>
                <div style="margin-left:-24px;">{hala_char}</div>
              </div>
              <div style="position:relative; width:280px; height:64px; border-radius:14px; overflow:hidden; box-shadow:0 4px 12px rgba(0,0,0,0.15); margin-top:4px; background:white; display:flex; align-items:center; justify-content:center;">
                <div style="font-size:13px; font-weight:700; color:#c9184a; text-align:center; padding:6px;">
                  🎟️ BONUS: 1 Million Free Hugs + Ice Cream Date! ❤️
                </div>
                <canvas id="scratch" width="280" height="64" style="position:absolute; top:0; left:0; cursor:pointer;"></canvas>
              </div>
            </div>
            <script>
              const canvas = document.getElementById('scratch');
              const ctx = canvas.getContext('2d');
              ctx.fillStyle = '#ff758f';
              ctx.fillRect(0, 0, 280, 64);
              ctx.fillStyle = '#ffffff';
              ctx.font = 'bold 14px Quicksand, sans-serif';
              ctx.textAlign = 'center';
              ctx.fillText('✨ SCRATCH HERE FOR BONUS! ✨', 140, 37);

              let drawing = false;
              function scratchAt(x, y) {{
                ctx.globalCompositeOperation = 'destination-out';
                ctx.beginPath();
                ctx.arc(x, y, 16, 0, Math.PI * 2);
                ctx.fill();
              }}
              canvas.addEventListener('mousedown', () => drawing = true);
              canvas.addEventListener('mouseup', () => drawing = false);
              canvas.addEventListener('mousemove', (e) => {{
                if (!drawing) return;
                const r = canvas.getBoundingClientRect();
                scratchAt(e.clientX - r.left, e.clientY - r.top);
              }});
              canvas.addEventListener('touchmove', (e) => {{
                e.preventDefault();
                const r = canvas.getBoundingClientRect();
                const t = e.touches[0];
                scratchAt(t.clientX - r.left, t.clientY - r.top);
              }});
            </script>
            """
            components.html(html, height=315)

    elif hug_id == "goodnight":
        sleep_rahul = get_character_svg(is_hala=False, shirt=shirt_main, accent=shirt_accent, sleeping=True)
        sleep_hala = get_character_svg(is_hala=True, shirt="#ff758f", accent="#e63963", sleeping=True)
        stars_html = "".join(
            f'<div style="position:absolute; top:{12 + (i*17)%55}px; left:{10 + i*13}%; font-size:14px; animation: twinkle {1.5 + (i%3)*0.5}s infinite;">✨</div>'
            for i in range(7)
        )
        html = f"""
        {common_css}
        <div class="stage" style="background: linear-gradient(180deg, #0f172a, #311042);">
          {stars_html}
          <div style="position:absolute; top:14px; right:24px; font-size:34px;">🌙</div>
          <div style="position:absolute; top:38px; left:40px; color:#fbcfe8; font-size:15px; animation: gentleBounce 2s infinite;">Zzz... 💕</div>
          <div style="display:flex; align-items:center; margin-top:26px;">
            <div style="margin-right:-24px; z-index:2;">{sleep_rahul}</div>
            <div style="margin-left:-24px;">{sleep_hala}</div>
          </div>
          <div style="width:210px; height:52px; margin-top:-42px; z-index:4; background:linear-gradient(90deg, #ff758f, #c77dff); border-radius:20px 20px 10px 10px; border-top:5px solid #ffe5ec; display:flex; align-items:center; justify-content:center; color:white; font-weight:700; font-size:12px;">
            Sweet Dreams, {GIRLFRIEND_NAME} 💤
          </div>
        </div>
        """
        components.html(html, height=265)

    elif hug_id == "secret_vip":
        rahul_vip = get_character_svg(is_hala=False, shirt=shirt_main, accent=shirt_accent, love_eyes=True)
        hala_vip = get_character_svg(is_hala=True, shirt="#ff758f", accent="#e63963", love_eyes=True)
        html = f"""
        {common_css}
        <div class="stage" style="background: linear-gradient(135deg, #ff758f, #c77dff);">
          {hearts_html}
          <div style="position:absolute; top:10px; font-size:22px;">👑 SECRET VIP HUG UNLOCKED 👑</div>
          <div style="display:flex; align-items:center; animation: squeezePulse 1.4s infinite; margin-top:16px;">
            <div style="margin-right:-26px; z-index:2;">{rahul_vip}</div>
            <div style="margin-left:-26px;">{hala_vip}</div>
          </div>
          <div style="color:white; font-weight:700; font-size:14px;">Forever & Always, {YOUR_NAME} + {GIRLFRIEND_NAME} 💍</div>
        </div>
        """
        components.html(html, height=265)


# ==============================================================================
# STORY GAME RUNNER: ARGUE IN JUNGLE
# ==============================================================================
def render_argue_in_jungle_arcade():
    stage = st.session_state.jungle_stage
    love = st.session_state.jungle_love
    hp = st.session_state.jungle_hp

    if st.button("← Exit Story Game to Scenarios"):
        st.session_state.selected_scenario = None
        reset_jungle_game()
        st.rerun()

    st.markdown("## 🕹️ Argue in Jungle")

    love_display = "999% MAX!!" if stage == 5 else f"{love}%"
    st.markdown(
        f"""
        <div class="arcade-hud">
            <div style="display:flex; justify-content:space-between; font-weight:700; font-size:0.95rem;">
                <span>❤️ LOVE METER: {love_display}</span>
                <span>🕹️ LEVEL {min(stage, 5)} / 5</span>
                <span>🏕️ SURVIVAL HP: {hp}%</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    fire_lit = "fire" in st.session_state.jungle_survived_tasks or stage >= 4
    render_jungle_arcade_scene(stage, fire_lit=fire_lit)

    if stage == 1:
        st.markdown(
            f"""
            <div class="story-card">
                <b>🌴 LEVEL 1: Lost in the Wild!</b><br><br>
                {YOUR_NAME} promised {GIRLFRIEND_NAME} a "super easy 15-minute scenic jungle walk."<br>
                Fast forward two hours: the trail is gone, the trees look identical in every direction, and {YOUR_NAME}'s compass is spinning like a fidget spinner.<br><br>
                <b>Choose your opening move, Player 1 ({GIRLFRIEND_NAME}):</b>
            </div>
            """,
            unsafe_allow_html=True,
        )
        c1, c2 = st.columns(2)
        with c1:
            if st.button("🗺️ 'Let me see that map, Rahul!'", use_container_width=True, type="primary"):
                st.session_state.jungle_stage = 2
                st.session_state.jungle_hp = 85
                st.session_state.jungle_log = f"{YOUR_NAME}: 'I swear the waterfall was right here five minutes ago!' 😅"
                st.rerun()
        with c2:
            if st.button("🦋 'Ooh look, shiny butterflies! Follow them!'", use_container_width=True):
                st.session_state.jungle_stage = 2
                st.session_state.jungle_hp = 85
                st.session_state.jungle_log = "You both followed the butterflies right into a giant bush. Now you're EVEN MORE lost! 😂"
                st.rerun()

    elif stage == 2:
        if st.session_state.jungle_log:
            st.info(st.session_state.jungle_log)

        st.markdown(
            f"""
            <div class="story-card">
                <b>⚡ LEVEL 2: The Great Jungle Argument!</b><br><br>
                Your feet hurt, a tiny mosquito just buzzed past your ear, and {YOUR_NAME} keeps insisting he <i>"knows a shortcut."</i><br>
                Time to settle this! Pick an argue move:
            </div>
            """,
            unsafe_allow_html=True,
        )

        a1, a2, a3 = st.columns(3)
        with a1:
            if st.button("😤 Blame Rahul's GPS", use_container_width=True):
                st.session_state.jungle_love = max(55, love - 10)
                st.session_state.jungle_argued = True
                st.session_state.jungle_log = f"💥 CRITICAL HIT! {YOUR_NAME}: 'Hey! My internal GPS works fine... usually!' 🙈"
                st.rerun()
        with a2:
            if st.button("🙄 Cross Arms & Glare", use_container_width=True):
                st.session_state.jungle_love = max(55, love - 10)
                st.session_state.jungle_argued = True
                st.session_state.jungle_log = f"⚡ {YOUR_NAME}: 'Okay okay, don't give me that cute angry face, I'm trying to concentrate!' 🥺"
                st.rerun()
        with a3:
            if st.button("🤭 Try Not to Laugh", use_container_width=True):
                st.session_state.jungle_love = min(90, love + 5)
                st.session_state.jungle_argued = True
                st.session_state.jungle_log = f"💕 {YOUR_NAME} caught your tiny smile: 'AHA! You're not even really mad at me!' 😜"
                st.rerun()

        if st.session_state.jungle_argued:
            if st.button("🌑 Wait... the sun is setting! Continue →", use_container_width=True, type="primary"):
                st.session_state.jungle_stage = 3
                st.session_state.jungle_hp = 60
                st.session_state.jungle_log = "🌙 Dusk falls over the jungle! Spooky owl noises echo nearby... time to team up!"
                st.rerun()

    elif stage == 3:
        if st.session_state.jungle_log:
            st.warning(st.session_state.jungle_log)

        done_count = len(st.session_state.jungle_survived_tasks)
        st.markdown(
            f"""
            <div class="story-card">
                <b>🏕️ LEVEL 3: Survive the Jungle Together! ({done_count}/2 Tasks Done)</b><br><br>
                Arguing won't keep you safe in the dark! Suddenly {YOUR_NAME} grabs your hand: <i>"Okay, truce! Team Hala & Rahul back in action!"</i><br>
                Complete <b>any 2 survival moves</b> together to survive the night:
            </div>
            """,
            unsafe_allow_html=True,
        )

        s1, s2, s3 = st.columns(3)
        with s1:
            done_fire = "fire" in st.session_state.jungle_survived_tasks
            if st.button("🔥 Campfire ✅" if done_fire else "🔥 Build Campfire", disabled=done_fire, use_container_width=True):
                st.session_state.jungle_survived_tasks.add("fire")
                st.session_state.jungle_hp = min(100, hp + 20)
                st.session_state.jungle_love = min(95, love + 15)
                st.session_state.jungle_log = f"🔥 Crackling fire lit! {YOUR_NAME} cheered like he just invented electricity!"
                st.rerun()
        with s2:
            done_snack = "snack" in st.session_state.jungle_survived_tasks
            if st.button("🍌 Snacks ✅" if done_snack else "🍌 Share Snacks", disabled=done_snack, use_container_width=True):
                st.session_state.jungle_survived_tasks.add("snack")
                st.session_state.jungle_hp = min(100, hp + 20)
                st.session_state.jungle_love = min(95, love + 15)
                st.session_state.jungle_log = f"🍌 {YOUR_NAME} gave you the bigger half of the last jungle snack. True love!"
                st.rerun()
        with s3:
            done_leaf = "leaf" in st.session_state.jungle_survived_tasks
            if st.button("🌿 Shelter ✅" if done_leaf else "🌿 Cozy Shelter", disabled=done_leaf, use_container_width=True):
                st.session_state.jungle_survived_tasks.add("leaf")
                st.session_state.jungle_hp = min(100, hp + 20)
                st.session_state.jungle_love = min(95, love + 15)
                st.session_state.jungle_log = "🌿 Cozy leaf hut built! Surprisingly waterproof and super snuggly!"
                st.rerun()

        if len(st.session_state.jungle_survived_tasks) >= 2:
            if st.button("✨ Night Survived! Sit by the Campfire →", use_container_width=True, type="primary"):
                st.session_state.jungle_stage = 4
                st.session_state.jungle_hp = 100
                st.session_state.jungle_log = ""
                st.rerun()

    elif stage == 4:
        st.markdown(
            f"""
            <div class="story-card">
                <b>🔥 LEVEL 4: Warm Fire, Quiet Stars & One Confession</b><br><br>
                Safe, warm, and well-fed, you both sit side-by-side watching sparks float up toward the stars.<br><br>
                {YOUR_NAME} looks over at you softly and whispers:<br>
                <i>"Okay fine... maybe I WAS holding the map upside down. You were right the whole time, {GIRLFRIEND_NAME}. "
                "Thank you for saving us—and honestly? Even getting totally lost in a jungle feels like magic as long as it's with you."</i> ❤️
            </div>
            """,
            unsafe_allow_html=True,
        )
        f1, f2 = st.columns(2)
        with f1:
            if st.button("🥊 Playfully Punch Arm & Hug Him", use_container_width=True, type="primary"):
                st.session_state.jungle_stage = 5
                st.session_state.jungle_love = 999
                st.session_state.completed_stories.add("argue_in_jungle")
                st.balloons()
                st.rerun()
        with f2:
            if st.button("🔥 Pull Him Closer Under the Stars", use_container_width=True, type="primary"):
                st.session_state.jungle_stage = 5
                st.session_state.jungle_love = 999
                st.session_state.completed_stories.add("argue_in_jungle")
                st.balloons()
                st.rerun()

    elif stage == 5:
        st.markdown(
            f"""
            <div class="hug-msg-box" style="border-left-color:#00f5d4;">
                <h3 style="margin-top:0;">🏆 STORY GAME CLEARED: LOVE WINS! 🏆</h3>
                Even when we argue over silly directions, even when the jungle gets dark—we always figure it out together, survive anything, and end up loving each other even more.<br><br>
                <b>Final Score:</b> {GIRLFRIEND_NAME} + {YOUR_NAME} = <b>Infinite Love & Zero Regrets!</b> ❤️🌴
            </div>
            """,
            unsafe_allow_html=True,
        )
        v1, v2 = st.columns(2)
        with v1:
            if st.button("🔄 Play Story Again", use_container_width=True):
                reset_jungle_game()
                st.rerun()
        with v2:
            if st.button(f"🏆 Tell {YOUR_NAME} I Beat the Story!", use_container_width=True, type="primary"):
                st.balloons()
                st.success(f"WINNER WINNER! Screenshot this victory screen and send it to {YOUR_NAME} to claim your real-life victory hug! 🤗💗")


# ==============================================================================
# HUG DATA DEFINITIONS
# ==============================================================================
HUGS = {
    "miss_you": {
        "title": "🥺 I Miss You Hug",
        "subtitle": f"When {YOUR_NAME} is missing {GIRLFRIEND_NAME} terribly",
        "message": f'"Close your eyes, {GIRLFRIEND_NAME}. Imagine I\'m holding you really tight right now. I miss you, sweetheart."',
    },
    "never_ending": {
        "title": "🧸 The Never-Ending Hug",
        "subtitle": "When you don't want to let her go",
        "message": '"Warning! This hug has no release button. You\'re stuck with me!"',
    },
    "forehead_kiss": {
        "title": "😘 The Forehead Kiss Hug",
        "subtitle": "A gentle, comforting hug",
        "message": '"You\'re safe, you\'re loved, and you never have to face everything alone."',
    },
    "tightest": {
        "title": "🥰 The Tightest Hug",
        "subtitle": "When she needs extra love",
        "message": '"If I could squeeze all my love into one hug, you wouldn\'t be able to escape!"',
    },
    "bad_day": {
        "title": "🌧️ The Bad Day Hug",
        "subtitle": "When she's sad or having a difficult day",
        "message": '"Forget everything for a moment. You don\'t have to be strong all the time. Come here, my girl."',
    },
    "surprise": {
        "title": "❤️ The Surprise Hug",
        "subtitle": "An unexpected romantic surprise",
        "message": f'"Surprise! Someone secretly ordered 1 million hugs for you. Sender: {YOUR_NAME}."',
    },
    "goodnight": {
        "title": "🌙 The Goodnight Hug",
        "subtitle": "Before she goes to sleep",
        "message": f'"One last hug before you sleep. Sweet dreams, my {GIRLFRIEND_NAME}."',
    },
}


# ==============================================================================
# SIDEBAR (CHARACTER STYLE, OUTFIT & STATS)
# ==============================================================================
with st.sidebar:
    st.header("👫 Characters & Outfits")
    st.session_state.char_style = st.radio(
        "Character Style:",
        ["👫 Chibi Hala & Rahul", "🧸 Cute Teddies"],
    )
    st.session_state.teddy_outfit = st.radio(
        f"Dress {YOUR_NAME}:",
        ["Rahul's Hoodie", "Cozy Pajamas", "Classic Tee"],
    )
    st.caption("✨ Changes both characters across the game, hugs & stories!")
    st.divider()
    st.metric("💗 Total Hugs Claimed", st.session_state.total_hugs)
    st.metric("✨ Unique Hugs Explored", f"{len(st.session_state.unlocked_hugs)} / 7")
    st.metric("📖 Scenarios Completed", f"{len(st.session_state.completed_stories)} / {len(SCENARIOS)}")


# ==============================================================================
# TOP HEADER + TIME-AWARE GREETING
# ==============================================================================
hour = get_ist_hour()
if 5 <= hour < 12:
    time_msg = f"Good morning, sunshine {GIRLFRIEND_NAME}! ☀️"
elif 12 <= hour < 17:
    time_msg = f"Happy afternoon, {GIRLFRIEND_NAME}! Hope you're smiling 💕"
elif 17 <= hour < 22:
    time_msg = f"Good evening, {GIRLFRIEND_NAME}! Time to unwind 🌆"
else:
    time_msg = f"Late night thoughts, {GIRLFRIEND_NAME}? Don't forget your Goodnight Hug 🌙"

st.markdown(
    f"""
    <div class="hero-box">
        <h1 style="margin-bottom:4px;">💗 {GIRLFRIEND_NAME}'s Hug Collection</h1>
        <p style="margin:0; font-weight:600;">{time_msg}</p>
        <div style="margin-top:10px;">
            <span class="badge-pill">🤗 Hugs Claimed: {st.session_state.total_hugs}</span>
            <span class="badge-pill">🧸 Explored: {len(st.session_state.unlocked_hugs)}/7</span>
            <span class="badge-pill">📖 Scenarios: {len(st.session_state.completed_stories)}/{len(SCENARIOS)}</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# MAIN NAVIGATION BAR (5 TABS INCLUDING ADVENTURE DASH GAME TAB!)
# ==============================================================================
nav1, nav2, nav3, nav4, nav5 = st.columns(5)
with nav1:
    if st.button("HUGS 🤗", use_container_width=True, type="primary" if st.session_state.active_view == "menu" else "secondary"):
        st.session_state.active_view = "menu"
        st.session_state.selected_hug = None
        st.session_state.selected_scenario = None
        st.rerun()
with nav2:
    if st.button("🎮 Adventure Dash", use_container_width=True, type="primary" if st.session_state.active_view == "game" else "secondary"):
        st.session_state.active_view = "game"
        st.rerun()
with nav3:
    if st.button("📖 Stories", use_container_width=True, type="primary" if st.session_state.active_view == "stories" else "secondary"):
        st.session_state.active_view = "stories"
        st.session_state.selected_scenario = None
        st.rerun()
with nav4:
    if st.button("🔒 VIP Hug", use_container_width=True, type="primary" if st.session_state.active_view == "quiz" else "secondary"):
        st.session_state.active_view = "quiz"
        st.rerun()
with nav5:
    if st.button("🎟️ Vouchers", use_container_width=True, type="primary" if st.session_state.active_view == "vouchers" else "secondary"):
        st.session_state.active_view = "vouchers"
        st.rerun()


# ==============================================================================
# VIEW 1: HUG COLLECTION MENU
# ==============================================================================
if st.session_state.active_view == "menu":
    st.subheader(f"💭 How is {GIRLFRIEND_NAME}'s heart feeling right now?")
    mood_choice = st.radio(
        "Pick your mood for a recommendation:",
        ["Just browsing 💕", "Missing Rahul 🥺", "Had a rough day 🌧️", "Need extra love 🥰", "Sleepy 🌙"],
        horizontal=True,
        label_visibility="collapsed",
    )
    st.session_state.mood = mood_choice

    mood_map = {
        "Missing Rahul 🥺": ("miss_you", "🥺 I Miss You Hug"),
        "Had a rough day 🌧️": ("bad_day", "🌧️ The Bad Day Hug"),
        "Need extra love 🥰": ("tightest", "🥰 The Tightest Hug"),
        "Sleepy 🌙": ("goodnight", "🌙 The Goodnight Hug"),
    }
    if mood_choice in mood_map:
        rec_id, rec_label = mood_map[mood_choice]
        st.info(f"✨ **Recommended for you right now:** {rec_label}")
        if st.button(f"Open {rec_label} →", use_container_width=True):
            st.session_state.selected_hug = rec_id
            st.session_state.active_view = "hug"
            claim_hug(rec_id)
            st.rerun()

    st.markdown("---")
    st.subheader("🧸 Pick a Hug Card")

    hug_keys = list(HUGS.keys())
    for i in range(0, len(hug_keys), 2):
        cols = st.columns(2)
        for j in range(2):
            if i + j < len(hug_keys):
                key = hug_keys[i + j]
                info = HUGS[key]
                explored = " ✅" if key in st.session_state.unlocked_hugs else ""
                with cols[j]:
                    st.markdown(
                        f"""
                        <div style="background:{card_bg}; border:2px solid {card_border}; border-radius:18px; padding:14px; margin-bottom:8px; min-height:95px;">
                            <div style="font-weight:700; font-size:1.05rem;">{info['title']}{explored}</div>
                            <div style="font-size:0.86rem; opacity:0.85; margin-top:4px;">{info['subtitle']}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    if st.button("Get Hug 💗", key=f"btn_{key}", use_container_width=True):
                        st.session_state.selected_hug = key
                        st.session_state.active_view = "hug"
                        st.session_state.squeeze_power = 0
                        st.session_state.umbrella_called = False
                        st.session_state.gift_opened = False
                        claim_hug(key)
                        st.rerun()

    st.markdown("---")
    st.subheader("🏺 Jar of Reasons Why I Love You")
    if st.button("Pull a Sweet Note from the Jar 💌", use_container_width=True):
        st.session_state.current_reason = random.choice(REASONS_I_LOVE_YOU)
    if st.session_state.current_reason:
        st.markdown(
            f'<div class="reason-pill">💖 "{st.session_state.current_reason}"</div>',
            unsafe_allow_html=True,
        )


# ==============================================================================
# VIEW 2 (GAME TAB): HALA & RAHUL: ADVENTURE DASH
# ==============================================================================
elif st.session_state.active_view == "game":
    st.subheader(f"🎮 {GIRLFRIEND_NAME} & {YOUR_NAME}: Adventure Dash")
    st.caption(
        f"Run together through **3 Worlds** (🌴 Jungle → 🌧️ Rainy Night → 🌙 Starlight Paradise), "
        f"enjoy live banter, unlock **Surprise Chests**, and try to beat {YOUR_NAME}'s **{RAHUL_HIGH_SCORE} pts**!"
    )

    render_adventure_dash_game()
    play_optional_audio("dash_cheer", f"🎙️ Victory voice cheer from {YOUR_NAME}:")

    if st.button(f"🏆 I Beat {RAHUL_HIGH_SCORE} pts! Send Victory Fireworks to {YOUR_NAME}! 🎉", use_container_width=True):
        st.balloons()
        st.success(f"👑 QUEEN OF THE ADVENTURE! Screenshot your score and send it to {YOUR_NAME} to claim your victory prize & huge hug! 💗")


# ==============================================================================
# VIEW 3: INDIVIDUAL HUG EXPERIENCE
# ==============================================================================
elif st.session_state.active_view == "hug" and st.session_state.selected_hug:
    hug_id = st.session_state.selected_hug
    info = HUGS[hug_id]

    if st.button("← Back to All Hugs"):
        st.session_state.active_view = "menu"
        st.rerun()

    st.markdown(f"## {info['title']}")
    st.caption(info["subtitle"])

    render_hug_animation(hug_id)

    if hug_id == "tightest":
        st.progress(min(st.session_state.squeeze_power, 100) / 100)
        c1, c2 = st.columns(2)
        with c1:
            if st.button("🫂 SQUEEZE HARDER!", use_container_width=True, type="primary"):
                st.session_state.squeeze_power += 25
                if st.session_state.squeeze_power == 100:
                    st.balloons()
                st.rerun()
        with c2:
            if st.button("🔄 Reset Meter", use_container_width=True):
                st.session_state.squeeze_power = 0
                st.rerun()

    elif hug_id == "bad_day":
        if not st.session_state.umbrella_called:
            if st.button(f"☂️ Call {YOUR_NAME}", use_container_width=True, type="primary"):
                st.session_state.umbrella_called = True
                st.rerun()

    elif hug_id == "surprise":
        if not st.session_state.gift_opened:
            if st.button("🎁 OPEN GIFT BOX!", use_container_width=True, type="primary"):
                st.session_state.gift_opened = True
                st.balloons()
                st.rerun()

    st.markdown(f'<div class="hug-msg-box">{info["message"]}</div>', unsafe_allow_html=True)
    play_optional_audio(hug_id)

    if hug_id in ("miss_you", "bad_day"):
        if st.button(f"📲 Send Virtual Squeeze Back to {YOUR_NAME}!", use_container_width=True):
            st.balloons()
            st.success(f"Squeeze received! Screenshot this and send it to {YOUR_NAME} for an instant real-life hug 🤗💗")


# ==============================================================================
# VIEW 4: SCENARIOS — STORIES, SURPRISES & STORY GAMES
# ==============================================================================
elif st.session_state.active_view == "stories":
    if st.session_state.selected_scenario is None:
        st.subheader(f"📖 {GIRLFRIEND_NAME}'s Scenarios: Stories, Games & Surprises ✨")
        st.write(f"Pick a scenario below to read a sweet story or play a mini story-game from {YOUR_NAME}:")

        for s_key, s_info in SCENARIOS.items():
            done_badge = " ✅" if s_key in st.session_state.completed_stories else ""
            btn_label = "Play Story Game 🕹️" if s_info.get("type") == "arcade" else "Open Story & Surprise 💌"
            st.markdown(
                f"""
                <div style="background:{card_bg}; border:2px solid {card_border}; border-radius:18px; padding:16px; margin-bottom:10px;">
                    <div style="font-weight:700; font-size:1.1rem;">{s_info['title']}{done_badge}</div>
                    <div style="font-size:0.9rem; opacity:0.88; margin-top:4px;">{s_info['subtitle']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button(btn_label, key=f"story_btn_{s_key}", use_container_width=True, type="primary"):
                st.session_state.selected_scenario = s_key
                st.session_state.story_step = 0
                st.session_state.story_surprise_opened = False
                st.session_state.chapter_guess = None
                st.session_state.bonus_smile_note = None
                if s_info.get("type") == "arcade":
                    reset_jungle_game()
                st.rerun()

        st.markdown("---")
        st.subheader(f"😊 {GIRLFRIEND_NAME}'s Instant Smile Machine")
        st.caption("Need a quick laugh or a burst of love right this second? Tap the button below!")
        if st.button("✨ Press for an Instant Smile! 😊", use_container_width=True):
            choices = [n for n in INSTANT_SMILE_NOTES if n != st.session_state.instant_smile]
            st.session_state.instant_smile = random.choice(choices)
        if st.session_state.instant_smile:
            st.markdown(
                f'<div class="reason-pill">{st.session_state.instant_smile}</div>',
                unsafe_allow_html=True,
            )

        st.markdown(
            f"""
            <div style="background:{card_bg}; border:2px dashed {card_border}; border-radius:18px; padding:14px; margin-top:14px; text-align:center; opacity:0.78;">
                ✨ <b>More Scenarios & Surprises Coming Soon...</b><br>
                <span style="font-size:0.85rem;">{YOUR_NAME} is always thinking of new ways to make you smile 💕</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    else:
        s_key = st.session_state.selected_scenario
        scenario = SCENARIOS[s_key]

        if scenario.get("type") == "arcade":
            render_argue_in_jungle_arcade()
        else:
            pages = scenario["pages"]
            step = st.session_state.story_step
            total_pages = len(pages)

            if st.button("← Back to All Scenarios"):
                st.session_state.selected_scenario = None
                st.session_state.story_step = 0
                st.session_state.story_surprise_opened = False
                st.session_state.chapter_guess = None
                st.session_state.bonus_smile_note = None
                st.rerun()

            st.markdown(f"## {scenario['title']}")
            st.caption(f"Page {step + 1} of {total_pages}")
            st.progress((step + 1) / total_pages)

            st.markdown(
                f'<div class="story-card">{pages[step]}</div>',
                unsafe_allow_html=True,
            )

            if scenario.get("has_guess") and step == 1:
                st.markdown(f"**Psst—quick guess before you turn the page:** What was going through {YOUR_NAME}'s head?")
                g1, g2, g3 = st.columns(3)
                with g1:
                    if st.button("How is Hala this cute? 🤔", use_container_width=True):
                        st.session_state.chapter_guess = "Correct! Honestly, it's still an unsolved mystery 😍"
                with g2:
                    if st.button("I need a Hala hug ASAP 🥺", use_container_width=True):
                        st.session_state.chapter_guess = "1000% accurate. Still waiting to collect it in person! 🤗"
                with g3:
                    if st.button("Both, obviously 😌", use_container_width=True):
                        st.session_state.chapter_guess = "Ding ding ding! You know me way too well 💖"
                if st.session_state.chapter_guess:
                    st.success(st.session_state.chapter_guess)

            nav_prev, nav_next = st.columns(2)
            with nav_prev:
                if step > 0:
                    if st.button("← Previous Page", use_container_width=True):
                        st.session_state.story_step -= 1
                        st.rerun()
            with nav_next:
                if step < total_pages - 1:
                    if st.button("Next Page →", use_container_width=True, type="primary"):
                        st.session_state.story_step += 1
                        st.rerun()

            if step == total_pages - 1:
                st.markdown("---")
                if not st.session_state.story_surprise_opened:
                    if st.button("🎁 Tap to Open Your Surprise!", use_container_width=True, type="primary"):
                        st.session_state.story_surprise_opened = True
                        st.session_state.completed_stories.add(s_key)
                        st.balloons()
                        st.rerun()
                else:
                    render_story_surprise_animation(night_mode=scenario.get("night_vibe", True))
                    st.markdown(
                        f"""
                        <div class="hug-msg-box" style="border-left-color:#c77dff;">
                            <h4 style="margin-top:0;">{scenario['surprise_title']}</h4>
                            {scenario['surprise_message']}
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    b1, b2 = st.columns(2)
                    with b1:
                        if st.button("🌟 Pop a Bonus Smile Note!", use_container_width=True):
                            choices = [n for n in INSTANT_SMILE_NOTES if n != st.session_state.bonus_smile_note]
                            st.session_state.bonus_smile_note = random.choice(choices)
                    with b2:
                        if st.button(f"😊 Tell {YOUR_NAME} I Smiled!", use_container_width=True, type="primary"):
                            st.balloons()
                            st.success(f"Yay! Take a screenshot and send it to {YOUR_NAME} right now for bonus hugs & kisses 😘💗")

                    if st.session_state.bonus_smile_note:
                        st.markdown(
                            f'<div class="reason-pill">{st.session_state.bonus_smile_note}</div>',
                            unsafe_allow_html=True,
                        )


# ==============================================================================
# VIEW 5: SECRET 8TH VIP HUG (MINI LOVE QUIZ)
# ==============================================================================
elif st.session_state.active_view == "quiz":
    if st.button("← Back to All Hugs"):
        st.session_state.active_view = "menu"
        st.rerun()

    if not st.session_state.quiz_passed:
        st.subheader("🔒 Unlock the Secret VIP Hug")
        st.write(f"Answer these 3 tiny questions to prove you're {YOUR_NAME}'s favorite person:")

        q1 = QUIZ_QUESTIONS[0]
        a1 = st.radio(q1["question"], q1["options"])

        q2 = QUIZ_QUESTIONS[1]
        a2 = st.text_input(q2["question"], placeholder=q2["placeholder"])

        q3 = QUIZ_QUESTIONS[2]
        a3 = st.radio(q3["question"], q3["options"])

        if st.button("Unlock Secret Hug 🔓", type="primary", use_container_width=True):
            ok1 = a1 == q1["answer"]
            ok2 = a2.strip().lower() == q2["answer"].strip().lower()
            ok3 = a3 == q3["answer"]
            if ok1 and ok2 and ok3:
                st.session_state.quiz_passed = True
                st.balloons()
                st.rerun()
            else:
                st.error("Hmm, close! Check your answers (hint: check the nickname!) 💕")
    else:
        st.subheader("👑 Secret VIP Hug Unlocked!")
        render_hug_animation("secret_vip")
        st.markdown(
            f"""
            <div class="hug-msg-box">
            "No matter how many miles, busy days, or sleepless nights come between us—my arms will always belong to you, {GIRLFRIEND_NAME}. You are my favorite chapter." ❤️
            </div>
            """,
            unsafe_allow_html=True,
        )


# ==============================================================================
# VIEW 6: HUG BANK & REAL-LIFE VOUCHERS
# ==============================================================================
elif st.session_state.active_view == "vouchers":
    if st.button("← Back to All Hugs"):
        st.session_state.active_view = "menu"
        st.rerun()

    st.subheader("🎟️ Hala's Real-Life Hug Vouchers")
    explored_count = len(st.session_state.unlocked_hugs)

    if explored_count < 3:
        st.warning(
            f"Explore at least **3 different hugs** in the collection to unlock your real-life vouchers! ({explored_count}/3 unlocked)"
        )
    else:
        st.success(f"Yay! You unlocked real-life vouchers! Screenshot any claimed voucher and send it to {YOUR_NAME} to redeem! 💕")
        vouchers = [
            "🎟️ 10-Minute Non-Stop Tight Cuddle",
            "🎟️ Free Ice Cream / Boba Date",
            "🎟️ 5 Forehead Kisses on Demand",
            "🎟️ Late-Night Movie & Blanket Fort",
        ]
        for v in vouchers:
            c1, c2 = st.columns([3, 1])
            with c1:
                st.markdown(f"**{v}**")
            with c2:
                already = v in st.session_state.claimed_vouchers
                if st.button("Claimed ✅" if already else "Claim!", key=f"v_{v}", disabled=already):
                    st.session_state.claimed_vouchers.append(v)
                    st.balloons()
                    st.rerun()


# ==============================================================================
# FOOTER & HIDDEN EASTER EGG
# ==============================================================================
st.markdown("<br><hr>", unsafe_allow_html=True)
f1, f2 = st.columns([5, 1])
with f1:
    st.caption(f"Made with endless love by {YOUR_NAME} exclusively for {GIRLFRIEND_NAME} 💗")
with f2:
    if st.button("✨", help="Psst...?", key="secret_egg"):
        st.session_state.easter_egg_clicks += 1

if st.session_state.easter_egg_clicks >= 3:
    st.markdown(
        f"""
        <div class="hug-msg-box" style="border-left-color:#c77dff;">
            {SECRET_LOVE_LETTER}
        </div>
        """,
        unsafe_allow_html=True,
    )
elif st.session_state.easter_egg_clicks > 0:
    st.caption(f"✨ Keep tapping... ({st.session_state.easter_egg_clicks}/3)")
```