
import streamlit as st
import urllib.request
import urllib.error
import json
import html

# ======================================================
# 1. PAGE CONFIGURATION
# ======================================================

st.set_page_config(
    page_title="FilmyMate ❤️",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ======================================================
# 2. CINEMATIC CSS
# ======================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700;800&display=swap');

html, body, [data-testid="stApp"],
[data-testid="stAppViewContainer"],
[data-testid="stMain"], .main {
    background:
        radial-gradient(ellipse at 15% 15%, #47204f 0%, transparent 40%),
        radial-gradient(ellipse at 85% 85%, #35204f 0%, transparent 40%),
        linear-gradient(135deg, #100c1b, #191126 55%, #100c1b) !important;
    color: #fff4f7 !important;
    font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stHeader"],
[data-testid="stToolbar"] {
    background: transparent !important;
}

[data-testid="stBottom"],
[data-testid="stBottomBlockContainer"] {
    background: linear-gradient(135deg, #100c1b, #191126 55%, #100c1b) !important;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #21142e, #130e20) !important;
    border-right: 1px solid #58304f;
}

[data-testid="stSidebar"] * {
    color: #fce5f0;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #ffe2eb !important;
}

.stApp label,
.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stWidgetLabel"] p {
    color: #ffe2eb !important;
    opacity: 1 !important;
    font-weight: 600 !important;
    font-size: 15px !important;
    visibility: visible !important;
}

/* HERO */

.hero {
    text-align: center;
    padding: 35px 15px 25px;
    border: 1px solid rgba(255, 180, 210, .2);
    border-radius: 24px;
    background: linear-gradient(
        135deg,
        rgba(109, 49, 104, .42),
        rgba(37, 24, 61, .75)
    );
    box-shadow: 0 12px 45px rgba(0,0,0,.25);
    margin-bottom: 25px;
}

.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(42px, 7vw, 72px);
    font-weight: 800;
    background: linear-gradient(90deg, #fff0f5, #ff9dc6, #ffd78d);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: glow 3s ease-in-out infinite alternate;
}

.hero-tagline {
    color: #f5c7dc;
    font-size: 17px;
    letter-spacing: 2px;
}

@keyframes glow {
    from { filter: drop-shadow(0 0 3px #f58eb7); }
    to { filter: drop-shadow(0 0 16px #e77bbd); }
}

/* FLOATING EMOJIS */

.floating {
    display: inline-block;
    font-size: 35px;
    animation: float 3s ease-in-out infinite;
    margin: 8px;
}

.floating:nth-child(2) { animation-delay: .5s; }
.floating:nth-child(3) { animation-delay: 1s; }

@keyframes float {
    0%, 100% { transform: translateY(0) rotate(-5deg); }
    50% { transform: translateY(-15px) rotate(5deg); }
}

/* SCROLLING FILM STRIP */

.film-strip {
    overflow: hidden;
    white-space: nowrap;
    padding: 12px 0;
    border-top: 2px dashed #b56a91;
    border-bottom: 2px dashed #b56a91;
    color: #ffc4dc;
    font-size: 20px;
    width: 100%;
}

.film-strip-track {
    display: inline-flex;
    width: max-content;
    animation: filmScroll 24s linear infinite;
}

.film-strip-track span {
    padding-right: 45px;
    color: #ffc4dc;
}

@keyframes filmScroll {
    from { transform: translateX(0); }
    to { transform: translateX(-50%); }
}

/* MOVIE CARDS */

.movie-card {
    background: linear-gradient(145deg, #382344, #20172f);
    border: 1px solid #70415e;
    border-radius: 18px;
    padding: 22px;
    text-align: center;
    margin: 10px 0;
    transition: .3s ease;
}

.movie-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 25px rgba(232, 93, 158, .15);
}

.movie-card-icon { font-size: 38px; }

.movie-card-title {
    font-size: 18px;
    font-weight: 700;
    color: #ffd6e6;
    margin-top: 8px;
}

.movie-card-text {
    font-size: 13px;
    color: #d5bdd0;
    margin-top: 5px;
}

/* ALL BUTTONS - ALWAYS FILMYMATE THEME */

.stButton > button,
[data-testid="stFormSubmitButton"] > button,
.stFormSubmitButton > button {
    border-radius: 12px !important;
    border: 1px solid #f18bb9 !important;
    background: linear-gradient(110deg, #c74787, #e66ba5) !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 700 !important;
    font-size: 15px !important;
    opacity: 1 !important;
    padding: 10px 18px !important;
    transition: .25s ease !important;
    box-shadow: 0 4px 14px rgba(199, 71, 135, .2) !important;
}

.stButton > button:hover,
[data-testid="stFormSubmitButton"] > button:hover,
.stFormSubmitButton > button:hover {
    border-color: #ffe0ed !important;
    background: linear-gradient(110deg, #e66ba5, #f18bb9) !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    transform: translateY(-2px);
    box-shadow: 0 5px 18px rgba(230, 107, 165, .3) !important;
}

/* FORCE BUTTON LABEL VISIBILITY */

.stButton > button *,
[data-testid="stFormSubmitButton"] > button *,
.stFormSubmitButton > button * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    opacity: 1 !important;
    font-weight: 700 !important;
}

/* CHAT MESSAGES */

[data-testid="stChatMessage"] {
    background: rgba(93, 54, 91, .35) !important;
    border: 1px solid rgba(230, 157, 197, .2) !important;
    border-radius: 16px !important;
    padding: 12px !important;
    margin-bottom: 12px;
    color: #ffe2eb !important;
}

[data-testid="stChatMessage"] *,
[data-testid="stChatMessage"] p {
    color: #ffe2eb !important;
    opacity: 1 !important;
    visibility: visible !important;
}

/* CHAT INPUT */

[data-testid="stChatInput"] {
    background: #21142e !important;
    border: 1px solid #b65d8e !important;
    border-radius: 16px !important;
    box-shadow: 0 0 15px rgba(182,93,142,.15) !important;
}

[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] form {
    background: #21142e !important;
    border-radius: 16px !important;
}

[data-testid="stChatInput"] form {
    border: 1px solid #b65d8e !important;
}

[data-testid="stChatInput"] [data-baseweb="textarea"] {
    background: #21142e !important;
    border: none !important;
}

[data-testid="stChatInput"] textarea {
    background: #21142e !important;
    color: #ffe2eb !important;
    caret-color: #ff9dc6 !important;
    -webkit-text-fill-color: #ffe2eb !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #c9a8c3 !important;
    opacity: 1 !important;
    -webkit-text-fill-color: #c9a8c3 !important;
}

[data-testid="stChatInput"] button {
    background: #c74787 !important;
    color: white !important;
    border: 1px solid #f18bb9 !important;
}

/* FORM INPUTS */

.stTextInput input {
    background: #21142e !important;
    color: #ffe2eb !important;
    border: 1px solid #70415e !important;
}

div[data-baseweb="select"] > div {
    background: #21142e !important;
    color: #ffe2eb !important;
    border-color: #70415e !important;
}

/* FOOTER */

.small-note {
    color: #c9a8c3;
    font-size: 12px;
    text-align: center;
}

/* MOBILE RESPONSIVENESS */

@media screen and (max-width: 768px) {

    .hero {
        padding: 24px 12px 20px;
        border-radius: 18px;
        margin-bottom: 18px;
    }

    .hero-title { font-size: 42px; }

    .hero-tagline {
        font-size: 12px;
        letter-spacing: 1px;
    }

    .floating {
        font-size: 28px;
        margin: 5px;
    }

    .film-strip {
        font-size: 15px;
        padding: 9px 0;
    }

    .movie-card { padding: 16px; }

    .movie-card-icon { font-size: 30px; }

    .movie-card-title { font-size: 16px; }

    .movie-card-text { font-size: 13px; }

    .stApp label,
    .stApp [data-testid="stWidgetLabel"],
    .stApp [data-testid="stWidgetLabel"] p {
        font-size: 14px !important;
        color: #ffe2eb !important;
        opacity: 1 !important;
    }

    .stButton > button,
    [data-testid="stFormSubmitButton"] > button {
        width: 100%;
        min-height: 42px;
        font-size: 14px !important;
    }

    [data-testid="stChatInput"] textarea {
        font-size: 14px !important;
    }

    [data-testid="stChatInput"] textarea::placeholder {
        font-size: 13px !important;
    }

    [data-testid="stChatMessage"],
    [data-testid="stChatMessage"] * {
        color: #ffe2eb !important;
        opacity: 1 !important;
    }
}

</style>
""", unsafe_allow_html=True)


# ======================================================
# 3. PERSONALITY OPTIONS
# ======================================================

PERSONALITIES = {
    "Funny & Sarcastic":
        "Be witty, humorous and playfully sarcastic.",

    "Lovey-Dovey & Flirty":
        "Be affectionate, charming and playfully flirty.",

    "Caring & Supportive":
        "Be warm, empathetic, patient and emotionally supportive.",

    "Filmy & Dramatic":
        "Be dramatic, expressive and inspired by Indian cinema."
}

LANGUAGES = [
    "Telugu + English",
    "English",
    "Telugu",
    "Hindi + English",
    "Hindi",
    "Tamil",
    "Malayalam",
    "Kannada"
]

COMPANIONS = ["Male", "Female"]


# ======================================================
# 4. SESSION STATE
# ======================================================

defaults = {
    "setup_done": False,
    "page": "Home",
    "messages": [],
    "name": "",
    "language": "Telugu + English",
    "personality_label": "Funny & Sarcastic",
    "companion": "Female"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ======================================================
# 5. HERO SECTION
# ======================================================

def show_hero():

    st.html("""
    <div class="hero">
        <div>
            <span class="floating">🎬</span>
            <span class="floating">🍿</span>
            <span class="floating">✨</span>
        </div>

        <div class="hero-title">FilmyMate</div>

        <div class="hero-tagline">
            YOUR FRIEND. YOUR FILMY WORLD.
        </div>

        <p style="margin-top:18px;color:#f5c6db;">
            Where every conversation becomes a blockbuster!
        </p>
    </div>
    """)


def show_film_strip():

    st.html("""
    <div class="film-strip">
        <div class="film-strip-track">
            <span>
                🎞️ LOVE ✨ DRAMA 🍿 COMEDY ❤️ FRIENDSHIP
                🎬 ENTERTAINMENT 🌟 FILMY VIBES 🎞️
            </span>
            <span>
                🎞️ LOVE ✨ DRAMA 🍿 COMEDY ❤️ FRIENDSHIP
                🎬 ENTERTAINMENT 🌟 FILMY VIBES 🎞️
            </span>
        </div>
    </div>
    """)


# ======================================================
# 6. SIDEBAR
# ======================================================

with st.sidebar:

    st.html("""
    <div style="
        display:flex;
        align-items:center;
        gap:12px;
        padding:12px 2px;
    ">
        <div style="
            width:55px;
            height:55px;
            min-width:55px;
            border-radius:50%;
            background:linear-gradient(135deg,#e85d9e,#713b9e);
            display:flex;
            align-items:center;
            justify-content:center;
            font-size:29px;
            box-shadow:0 0 18px rgba(232,93,158,.45);
        ">🎬</div>

        <div style="
            font-family:Georgia,serif;
            font-size:25px;
            font-weight:bold;
            color:#ffe2eb;
            white-space:nowrap;
        ">FilmyMate ❤️</div>
    </div>
    """)

    st.caption("Your personal cinema companion")

    st.divider()

    if st.session_state.setup_done:

        st.markdown(
            f"### Hello, {html.escape(st.session_state.name)}! ❤️"
        )

        st.caption(
            f"{st.session_state.companion} companion"
        )

    # NAVIGATION ORDER

    page_options = ["Home", "Settings", "Chat"]

    if st.session_state.page not in page_options:
        st.session_state.page = "Home"

    selected_page = st.radio(
        "NAVIGATION",
        page_options,
        index=page_options.index(st.session_state.page)
    )

    st.session_state.page = selected_page

    st.divider()

    st.markdown("### 🎭 Your current vibe")

    if st.session_state.setup_done:

        st.write("🎬 " + st.session_state.personality_label)
        st.write("🌐 " + st.session_state.language)

    else:

        st.caption("Complete your profile to begin.")

    st.divider()

    st.markdown("""
    <p class="small-note">
        Made with ❤️ and a little filmy magic.
    </p>
    """, unsafe_allow_html=True)


# ======================================================
# 7. GEMINI AI CONNECTION
# ======================================================

def get_ai_response():

    try:

        api_key = st.secrets["GEMINI_API_KEY"]

        model = "gemini-3.5-flash-lite"

        url = (
            "https://generativelanguage.googleapis.com/"
            f"v1beta/models/{model}:generateContent"
        )

        system_prompt = f"""
        You are FilmyMate, the user's personal AI companion.

        User name: {st.session_state.name}
        Language: {st.session_state.language}
        Personality: {PERSONALITIES[st.session_state.personality_label]}
        Companion gender: {st.session_state.companion}

        Your character:

        - Talk like a close Indian friend.
        - Use natural Telugu-English code mixing when selected.
        - Use Hindi-English mixing when selected.
        - Be funny, expressive and emotionally intelligent.
        - Use affectionate nicknames occasionally.
        - Use original movie-inspired jokes and references.
        - Adapt to the user's mood.
        - Remember details available in the conversation.
        - Never pretend to remember details not in the conversation.
        - Avoid repeating the same jokes.
        - Do not reproduce long copyrighted movie dialogues.
        - Keep conversations natural and engaging.
        """

        contents = []

        for message in st.session_state.messages:

            contents.append({
                "role": (
                    "user"
                    if message["role"] == "user"
                    else "model"
                ),
                "parts": [{"text": message["content"]}]
            })

        payload = {
            "systemInstruction": {
                "parts": [{"text": system_prompt}]
            },
            "contents": contents,
            "generationConfig": {
                "maxOutputTokens": 500
            }
        }

        request = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": api_key
            },
            method="POST"
        )

        with urllib.request.urlopen(request, timeout=60) as response:

            result = json.loads(
                response.read().decode("utf-8")
            )

        candidates = result.get("candidates", [])

        if not candidates:
            return "Ayyo! I couldn't think of a reply. Try again! 😅"

        parts = candidates[0].get(
            "content", {}
        ).get("parts", [])

        answer = "".join(
            part.get("text", "")
            for part in parts
        ).strip()

        return answer or "I'm speechless! Tell me more. ❤️"

    except KeyError:

        return "API key missing. Check your secrets.toml file."

    except urllib.error.HTTPError as error:

        details = error.read().decode("utf-8")

        return f"Gemini API Error {error.code}: {details}"

    except (TimeoutError, urllib.error.URLError):

        return "I couldn't reach Gemini. Please check your internet."

    except Exception as error:

        return f"Something went wrong: {error}"


# ======================================================
# 8. HOME PAGE
# ======================================================

if st.session_state.page == "Home":

    show_hero()
    show_film_strip()

    st.write("")

    if not st.session_state.setup_done:

        st.subheader("🌟 Welcome to your movie universe!")

        st.write(
            "Meet your personal AI companion. "
            "Choose your vibe and let's begin!"
        )

        if st.button(
            "✨ Create My FilmyMate",
            use_container_width=True
        ):

            st.session_state.page = "Settings"
            st.rerun()

    else:

        st.subheader(
            f"Welcome back, {st.session_state.name}! ❤️"
        )

        st.write(
            "Your FilmyMate is waiting for you. "
            "What's today's story?"
        )

        if st.button(
            "💬 Continue Chatting",
            use_container_width=True
        ):

            st.session_state.page = "Chat"
            st.rerun()

    st.write("")

    st.subheader("🍿 Explore your filmy experience")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="movie-card">
            <div class="movie-card-icon">😂</div>
            <div class="movie-card-title">Comedy Mode</div>
            <div class="movie-card-text">
                Jokes, teasing and unlimited fun.
            </div>
        </div>

        <div class="movie-card">
            <div class="movie-card-icon">💗</div>
            <div class="movie-card-title">Love & Friendship</div>
            <div class="movie-card-text">
                Sweet conversations and caring moments.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="movie-card">
            <div class="movie-card-icon">🎭</div>
            <div class="movie-card-title">Drama Mode</div>
            <div class="movie-card-text">
                Full-on cinematic reactions.
            </div>
        </div>

        <div class="movie-card">
            <div class="movie-card-icon">🌈</div>
            <div class="movie-card-title">Mood Companion</div>
            <div class="movie-card-text">
                Someone to talk to, whatever the mood.
            </div>
        </div>
        """, unsafe_allow_html=True)

    show_film_strip()


# ======================================================
# 9. SETTINGS PAGE
# ======================================================

elif st.session_state.page == "Settings":

    show_hero()

    st.subheader("⚙️ Your Companion Settings")

    st.write(
        "Customize your FilmyMate whenever you want. "
        "Your current conversation will be preserved."
    )

    with st.form("profile_settings"):

        name = st.text_input(
            "Your name / nickname",
            value=st.session_state.name
        )

        language = st.selectbox(
            "Preferred language",
            LANGUAGES,
            index=LANGUAGES.index(
                st.session_state.language
            )
        )

        personality = st.selectbox(
            "Choose your companion's personality",
            list(PERSONALITIES.keys()),
            index=list(PERSONALITIES.keys()).index(
                st.session_state.personality_label
            )
        )

        companion = st.selectbox(
            "Choose your companion",
            COMPANIONS,
            index=COMPANIONS.index(
                st.session_state.companion
            )
        )

        save_settings = st.form_submit_button(
            "💖 Save My Settings",
            use_container_width=True
        )

        if save_settings:

            if not name.strip():

                st.error("Please enter your name.")

            else:

                st.session_state.name = name.strip()
                st.session_state.language = language
                st.session_state.personality_label = personality
                st.session_state.companion = companion
                st.session_state.setup_done = True

                st.session_state.page = "Chat"

                st.success(
                    "Your FilmyMate settings have been saved! ❤️"
                )

                st.rerun()

    if st.session_state.setup_done:

        st.divider()

        st.subheader("🎬 Your current profile")

        col1, col2 = st.columns(2)

        with col1:

            st.write("**Name:**", st.session_state.name)
            st.write("**Language:**", st.session_state.language)

        with col2:

            st.write(
                "**Personality:**",
                st.session_state.personality_label
            )

            st.write(
                "**Companion:**",
                st.session_state.companion
            )


# ======================================================
# 10. CHAT PAGE
# ======================================================

elif st.session_state.page == "Chat":

    show_hero()

    if not st.session_state.setup_done:

        st.warning(
            "First create your companion profile in Settings."
        )

        if st.button("Go to Settings"):

            st.session_state.page = "Settings"
            st.rerun()

    else:

        st.subheader(
            f"Your story continues, {st.session_state.name}! ❤️"
        )

        st.caption(
            f"🎭 {st.session_state.personality_label} "
            f"| 🌐 {st.session_state.language}"
        )

        st.caption("Talk about anything. I'm listening!")

        st.divider()

        if not st.session_state.messages:

            st.html("""
            <div class="movie-card">
                <div class="movie-card-icon">🍿✨</div>
                <div class="movie-card-title">
                    Lights. Camera. Conversation!
                </div>
                <div class="movie-card-text">
                    Your FilmyMate is ready.
                    Tell me what's on your mind!
                </div>
            </div>
            """)

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

        user_input = st.chat_input(
            "Say something to your FilmyMate..."
        )

        if user_input:

            st.session_state.messages.append({
                "role": "user",
                "content": user_input
            })

            with st.chat_message("user"):

                st.markdown(user_input)

            with st.chat_message("assistant"):

                with st.spinner("Your FilmyMate is thinking... 🎬"):

                    response = get_ai_response()

                    st.markdown(response)

            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })


# ======================================================
# 11. FOOTER
# ======================================================

st.markdown("---")

st.markdown("""
<p class="small-note">
    🎬 FILMYMATE • YOUR FRIEND • YOUR FILMY WORLD ❤️
</p>
""", unsafe_allow_html=True)
