
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Chapter 23 | Birthday Celebration",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# FILE PATHS
# =========================================================

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"

PHOTOS = [
    ASSETS / "photo1.jpeg",
    ASSETS / "photo2.jpeg",
    ASSETS / "photo3.jpeg",
    ASSETS / "photo4.jpeg",
    ASSETS / "photo5.jpeg"
]

MUSIC = ASSETS / "birthday_music.mp3"

# =========================================================
# SESSION STATE
# =========================================================

if "page" not in st.session_state:
    st.session_state.page = "Welcome"


def go_to(page):
    st.session_state.page = page


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600;700;800&family=DM+Sans:wght@300;400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background:
        radial-gradient(circle at 15% 15%, #24114d 0%, transparent 35%),
        radial-gradient(circle at 85% 80%, #102d55 0%, transparent 35%),
        linear-gradient(135deg, #050713, #0b1024 55%, #09091a);
    color: #ffffff;
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stMain"] {
    background: transparent;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Navigation */

.nav-title {
    text-align: center;
    font-family: 'Cinzel', serif;
    font-size: 16px;
    letter-spacing: 5px;
    color: #d9c7ff;
    margin-bottom: 12px;
}

div.stButton > button {
    width: 100%;
    border-radius: 30px;
    border: 1px solid rgba(194, 160, 255, 0.35);
    background: rgba(255,255,255,0.06);
    color: #ffffff;
    font-weight: 600;
    padding: 0.65rem 1rem;
    transition: all 0.3s ease;
}

div.stButton > button:hover {
    border-color: #c49aff;
    background: rgba(153, 100, 255, 0.22);
    color: #ffffff;
    transform: translateY(-2px);
}

/* Welcome section */

.hero {
    text-align: center;
    padding: 55px 20px 35px;
    border: 1px solid rgba(205, 173, 255, 0.22);
    border-radius: 28px;
    background: linear-gradient(
        145deg,
        rgba(255,255,255,0.075),
        rgba(255,255,255,0.018)
    );
    box-shadow: 0 20px 80px rgba(0,0,0,0.35);
    backdrop-filter: blur(16px);
    animation: fadeIn 1.2s ease;
}

.eyebrow {
    color: #d8bfff;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 5px;
    margin-bottom: 25px;
}

.subtitle {
    color: #c9b8f4;
    font-size: 14px;
    letter-spacing: 4px;
    margin: 15px 0;
    font-weight: 500;
}

.main-title {
    font-family: 'Cinzel', serif;
    font-size: clamp(48px, 9vw, 90px);
    font-weight: 700;
    letter-spacing: 5px;
    margin: 12px 0;
    line-height: 1.2;
    background: linear-gradient(
        90deg,
        #ffffff,
        #d5b4ff,
        #7cc8ff,
        #ffffff
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.birthday-date {
    display: inline-block;
    color: #f4d58d;
    letter-spacing: 5px;
    font-size: 15px;
    margin: 25px 0;
    padding: 12px 24px;
    border-top: 1px solid rgba(244,213,141,0.4);
    border-bottom: 1px solid rgba(244,213,141,0.4);
}

.welcome-description {
    max-width: 680px;
    margin: 15px auto;
    color: #d1d2e5;
    font-size: 17px;
    line-height: 1.9;
}

.welcome-symbols {
    font-size: 27px;
    margin-top: 25px;
    letter-spacing: 10px;
}

/* General sections */

.section-heading {
    font-family: 'Cinzel', serif;
    text-align: center;
    font-size: clamp(30px, 5vw, 45px);
    color: #e5d5ff;
    margin: 25px 0 12px;
}

.section-subtitle {
    text-align: center;
    color: #aeb5d2;
    font-size: 15px;
    margin-bottom: 35px;
}

.glass-card {
    background: linear-gradient(
        145deg,
        rgba(255,255,255,0.09),
        rgba(255,255,255,0.025)
    );
    border: 1px solid rgba(200,180,255,0.2);
    border-radius: 22px;
    padding: 30px;
    box-shadow: 0 15px 45px rgba(0,0,0,0.2);
    margin-bottom: 20px;
}

.message-text {
    color: #e1e2f0;
    font-size: 17px;
    line-height: 2;
    text-align: center;
}

.gold-text {
    color: #f3d58f;
    font-family: 'Playfair Display', serif;
    font-style: italic;
    text-align: center;
    font-size: 25px;
}

/* Gallery */

.gallery-caption {
    text-align: center;
    color: #d8c7ff;
    font-family: 'Playfair Display', serif;
    font-size: 17px;
    padding: 12px 0 20px;
}

/* Celebration */

.cake {
    font-size: 110px;
    text-align: center;
    margin: 25px 0;
    animation: floatCake 3s ease-in-out infinite;
}

.number-23 {
    font-family: 'Cinzel', serif;
    font-size: clamp(90px, 17vw, 150px);
    font-weight: 800;
    text-align: center;
    background: linear-gradient(90deg, #f5d58d, #e8a8ff, #8dcaff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    text-shadow: 0 0 40px rgba(191,145,255,0.2);
}

.celebration-text {
    text-align: center;
    color: #e7d8ff;
    font-family: 'Cinzel', serif;
    font-size: 25px;
    letter-spacing: 3px;
}

/* Footer */

.footer {
    text-align: center;
    padding: 35px 10px 10px;
    color: #8d91ac;
    font-size: 12px;
    letter-spacing: 3px;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes floatCake {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-12px); }
}

/* Mobile responsiveness */

@media (max-width: 768px) {
    .block-container {
        padding: 1rem 1rem 2rem;
    }

    .hero {
        padding: 40px 15px;
    }

    .eyebrow {
        letter-spacing: 2px;
        font-size: 10px;
    }

    .subtitle {
        font-size: 11px;
        letter-spacing: 2px;
    }

    .birthday-date {
        font-size: 12px;
        letter-spacing: 3px;
    }

    .welcome-description {
        font-size: 14px;
    }

    .glass-card {
        padding: 20px;
    }

    .message-text {
        font-size: 15px;
    }

    .cake {
        font-size: 85px;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# NAVIGATION
# =========================================================

st.markdown(
    '<div class="nav-title">✦ CHAPTER 23 ✦</div>',
    unsafe_allow_html=True
)

nav_pages = [
    ("🏠 Welcome", "Welcome"),
    ("💜 Message", "Message"),
    ("📸 Memories", "Gallery"),
    ("🎂 Celebrate", "Celebrate"),
    ("✨ Surprise", "Surprise")
]

nav_columns = st.columns(5)

for col, (label, page_name) in zip(nav_columns, nav_pages):
    with col:
        if st.button(label, key=f"nav_{page_name}"):
            go_to(page_name)
            st.rerun()

st.markdown("---")


# =========================================================
# PAGE 1 - WELCOME
# =========================================================

if st.session_state.page == "Welcome":

    st.markdown("""
    <div class="hero">

        <div class="eyebrow">
            A SPECIAL DAY · A SPECIAL PERSON
        </div>

        <div style="
            font-size:55px;
            margin-bottom:15px;
        ">
            ✨ 🎂 ✨
        </div>

        <div class="subtitle">
            IT'S YOUR DAY!
        </div>

        <h1 class="main-title">
            CHAPTER 23
        </h1>

        <div class="subtitle">
            23 YEARS OF MEMORIES, DREAMS &amp; ADVENTURES.
        </div>

        <div class="birthday-date">
            17 · DECEMBER · 2026
        </div>

        <p class="welcome-description">
            A new chapter begins. A new year of dreams,
            opportunities, laughter and unforgettable memories.
            Today, the spotlight belongs entirely to you.
        </p>

        <div class="welcome-symbols">
            💜 💙 ✨
        </div>

    </div>
    """, unsafe_allow_html=True)

    st.write("")

    _, center, _ = st.columns([1, 2, 1])

    with center:
        if st.button("✨ UNLOCK YOUR SURPRISE", key="welcome_next"):
            go_to("Message")
            st.rerun()


# =========================================================
# PAGE 2 - SPECIAL BROTHER MESSAGE
# =========================================================

elif st.session_state.page == "Message":

    st.markdown("""
    <div class="section-heading">
        A MESSAGE FROM THE HEART
    </div>

    <div class="section-subtitle">
        Some relationships make life more beautiful.
    </div>

    <div class="glass-card">

        <div class="gold-text">
            To My Wonderful Brother 💜
        </div>

        <br>

        <div class="message-text">
            Life gives us many relationships, but having a
            brother like you is something truly special.
            Through every laugh, every memory and every moment,
            you have always been an important part of my journey.

            <br><br>

            As you step into Chapter 23, I wish you endless
            happiness, courage to chase your dreams, strength
            to overcome every challenge and success in
            everything you do.

            <br><br>

            Never stop smiling, never stop dreaming and
            always keep shining.

            <br><br>

            <span style="color:#f3d58f; font-size:22px;">
                Happy 23rd Birthday, Brother! ❤️
            </span>
        </div>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="gold-text">
        No matter where life takes us, I'll always be there for you.
    </div>
    """, unsafe_allow_html=True)

    if st.button("📸 EXPLORE OUR MEMORIES"):
        go_to("Gallery")
        st.rerun()


# =========================================================
# PAGE 3 - PHOTO GALLERY
# =========================================================

elif st.session_state.page == "Gallery":

    st.markdown("""
    <div class="section-heading">
        OUR BEAUTIFUL MEMORIES
    </div>

    <div class="section-subtitle">
        Every picture tells a story. Every memory is priceless.
    </div>
    """, unsafe_allow_html=True)

    captions = [
        "A memory worth keeping forever 💜",
        "Moments that make life beautiful ✨",
        "The smiles we will always remember 💙",
        "Together through every chapter ❤️",
        "More memories, more adventures ahead 🌟"
    ]

    for i in range(0, 5, 2):

        cols = st.columns(2)

        for j, col in enumerate(cols):

            index = i + j

            if index >= 5:
                break

            with col:

                if PHOTOS[index].exists():

                    st.image(
                        str(PHOTOS[index]),
                        use_container_width=True
                    )

                    st.markdown(
                        f'<div class="gallery-caption">{captions[index]}</div>',
                        unsafe_allow_html=True
                    )

                else:

                    st.warning(
                        f"Photo {index + 1} is missing. "
                        f"Upload {PHOTOS[index].name} into the assets folder."
                    )

    st.markdown("""
    <div class="gold-text">
        The best memories are still waiting to be created.
    </div>
    """, unsafe_allow_html=True)

    if st.button("🎂 IT'S TIME TO CELEBRATE"):
        go_to("Celebrate")
        st.rerun()


# =========================================================
# PAGE 4 - BIRTHDAY CELEBRATION
# =========================================================

elif st.session_state.page == "Celebrate":

    st.markdown("""
    <div class="section-heading">
        THE BIG CELEBRATION
    </div>

    <div class="section-subtitle">
        Today is all about YOU!
    </div>

    <div class="number-23">
        23
    </div>

    <div class="celebration-text">
        YEARS OF AWESOME
    </div>

    <div class="cake">
        🎂
    </div>

    <div class="gold-text">
        Make a wish. Dream big. Keep shining.
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    if st.button("🎉 LET'S CELEBRATE"):

        st.balloons()
        st.snow()

        st.success(
            "HAPPY 23RD BIRTHDAY! Wishing you an amazing year ahead! ❤️"
        )

    st.write("")

    if st.button("✨ OPEN YOUR FINAL SURPRISE"):
        go_to("Surprise")
        st.rerun()


# =========================================================
# PAGE 5 - FINAL SURPRISE
# =========================================================

elif st.session_state.page == "Surprise":

    st.markdown("""
    <div class="hero">

        <div style="font-size:65px;">
            🎉 🎂 🎁
        </div>

        <div class="section-heading">
            HAPPY BIRTHDAY, BROTHER!
        </div>

        <div class="number-23">
            23
        </div>

        <div class="celebration-text">
            CHEERS TO 23 YEARS!
        </div>

        <br>

        <div class="message-text">
            23 is not just another number. It's another chapter,
            another opportunity and another beautiful beginning.

            <br><br>

            May this year bring you closer to every dream you
            have ever imagined. Keep growing, keep achieving
            and keep making memories.

            <br><br>

            No matter how old we get, you'll always be my
            brother, my friend and someone I'll always stand beside.

            <br><br>

            <span style="color:#f3d58f; font-size:22px;">
                HAPPY 23RD BIRTHDAY! ❤️
            </span>
        </div>

        <br>

        <div class="gold-text">
            THE BEST IS YET TO COME.
        </div>

        <div style="font-size:30px; margin-top:25px;">
            💜 💙 ✨ ❤️
        </div>

    </div>
    """, unsafe_allow_html=True)

    st.write("")

    if st.button("🎊 CELEBRATE AGAIN"):
        st.balloons()
        st.snow()


# =========================================================
# BACKGROUND MUSIC
# =========================================================

st.markdown("---")

if MUSIC.exists():

    st.markdown("""
    <div style="
        text-align:center;
        color:#d8c7ff;
        font-family:'Cinzel',serif;
        letter-spacing:3px;
        font-size:13px;
        margin-bottom:12px;
    ">
        🎵 A LITTLE MUSIC FOR A BIG CELEBRATION 🎵
    </div>
    """, unsafe_allow_html=True)

    st.audio(
        str(MUSIC),
        format="audio/mpeg",
        autoplay=True,
        loop=True
    )

else:

    st.warning(
        "Birthday music file not found. "
        "Upload birthday_music.mp3 into the assets folder."
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    MADE WITH ❤️ FOR A VERY SPECIAL BROTHER
    <br><br>
    CHAPTER 23 · 17 DECEMBER 2026
</div>
""", unsafe_allow_html=True)
