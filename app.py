
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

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
# ASSET PATHS
# Exact filenames from your GitHub repository
# =========================================================

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"

PHOTOS = [
    ASSETS / "photo1.jpeg",
    ASSETS / "photo2.jpeg",
    ASSETS / "photo3.jpeg",
    ASSETS / "photo4.jpeg",
    ASSETS / "photo5.jpeg",
]

MUSIC = ASSETS / "birthday_music.mp3"


# =========================================================
# SESSION STATE
# =========================================================

if "page" not in st.session_state:
    st.session_state.page = "welcome"

if "celebrated" not in st.session_state:
    st.session_state.celebrated = False


# =========================================================
# GLOBAL CSS
# =========================================================

st.markdown(
    """
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Inter:wght@300;400;500;600;700;800&family=Playfair+Display:wght@400;500;600;700&display=swap');

    .stApp {
        background:
            radial-gradient(circle at 15% 20%, rgba(89, 40, 160, 0.25), transparent 35%),
            radial-gradient(circle at 85% 15%, rgba(25, 93, 190, 0.20), transparent 35%),
            radial-gradient(circle at 50% 90%, rgba(190, 135, 40, 0.10), transparent 35%),
            #080914;
        color: #ffffff;
        font-family: 'Inter', sans-serif;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    #MainMenu,
    footer {
        visibility: hidden;
    }

    [data-testid="stDecoration"] {
        display: none;
    }

    .block-container {
        max-width: 1150px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }

    .eyebrow {
        color: #d7b66a;
        letter-spacing: 5px;
        font-size: 12px;
        font-weight: 700;
        text-align: center;
        text-transform: uppercase;
        margin-bottom: 18px;
    }

    .main-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(48px, 8vw, 100px);
        font-weight: 700;
        line-height: 1.05;
        text-align: center;
        letter-spacing: 2px;
        background: linear-gradient(
            110deg,
            #ffffff 5%,
            #d9c2ff 35%,
            #8c9cff 65%,
            #f5d58b 95%
        );
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 10px 0;
    }

    .subtitle {
        color: #c1c2d6;
        font-size: 15px;
        letter-spacing: 4px;
        text-align: center;
        line-height: 1.8;
    }

    .section-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(34px, 5vw, 52px);
        color: #f3e8ff;
        text-align: center;
        margin-bottom: 12px;
    }

    .section-description {
        color: #aeb0c8;
        text-align: center;
        font-size: 15px;
        line-height: 1.8;
        margin-bottom: 35px;
    }

    .glass-card {
        background: linear-gradient(
            135deg,
            rgba(255,255,255,0.09),
            rgba(255,255,255,0.025)
        );
        border: 1px solid rgba(255,255,255,0.13);
        border-radius: 22px;
        padding: 30px;
        box-shadow: 0 15px 50px rgba(0,0,0,0.25);
        backdrop-filter: blur(15px);
    }

    .welcome-card {
        text-align: center;
        padding: 45px 20px 35px 20px;
        animation: fadeUp 1.2s ease;
    }

    .birthday-date {
        color: #e6c77e;
        font-size: 13px;
        letter-spacing: 4px;
        margin-top: 20px;
        text-align: center;
    }

    .welcome-description {
        max-width: 650px;
        margin: 22px auto;
        color: #c6c7d9;
        font-size: 16px;
        line-height: 1.9;
        text-align: center;
    }

    .message-card {
        background: linear-gradient(
            145deg,
            rgba(116, 77, 170, 0.17),
            rgba(35, 69, 135, 0.13)
        );
        border: 1px solid rgba(202, 176, 255, 0.22);
        border-radius: 25px;
        padding: clamp(25px, 5vw, 55px);
        box-shadow: 0 20px 60px rgba(0,0,0,0.25);
    }

    .message-text {
        font-family: 'Cormorant Garamond', serif;
        font-size: clamp(21px, 3vw, 28px);
        line-height: 1.8;
        color: #e8e4f4;
        text-align: center;
    }

    .message-signature {
        color: #e5c779;
        text-align: center;
        font-family: 'Playfair Display', serif;
        font-size: 23px;
        margin-top: 30px;
    }

    .gallery-caption {
        text-align: center;
        color: #d8c9f5;
        font-family: 'Cormorant Garamond', serif;
        font-size: 21px;
        margin-top: 8px;
        margin-bottom: 25px;
    }

    .cake-area {
        text-align: center;
        padding: 25px 10px;
    }

    .cake {
        font-size: clamp(90px, 16vw, 150px);
        display: inline-block;
        filter: drop-shadow(0 0 25px rgba(255, 183, 74, 0.4));
        animation: cakeFloat 3s ease-in-out infinite;
    }

    .cake-number {
        font-family: 'Playfair Display', serif;
        font-size: clamp(70px, 12vw, 115px);
        font-weight: 700;
        background: linear-gradient(120deg, #f8d77b, #ffffff, #b89aff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        line-height: 1.1;
        margin: 10px 0;
    }

    .cake-caption {
        color: #d0c6e9;
        font-size: 15px;
        letter-spacing: 3px;
        text-align: center;
    }

    .final-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(42px, 8vw, 85px);
        font-weight: 700;
        line-height: 1.2;
        text-align: center;
        background: linear-gradient(120deg, #ffffff, #e4b9ff, #f5d68d);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: fadeUp 1.5s ease;
    }

    .final-message {
        text-align: center;
        max-width: 700px;
        margin: 25px auto;
        color: #c7c6d9;
        font-size: 17px;
        line-height: 2;
    }

    .stButton > button {
        width: 100%;
        min-height: 48px;
        border-radius: 50px;
        border: 1px solid rgba(229, 199, 121, 0.65);
        background: linear-gradient(110deg, #6843a5, #3158a4);
        color: #ffffff;
        font-weight: 700;
        font-size: 13px;
        letter-spacing: 1.5px;
        transition: all 0.3s ease;
        box-shadow: 0 8px 25px rgba(73, 57, 155, 0.25);
    }

    .stButton > button:hover {
        transform: translateY(-3px);
        border-color: #f4d98e;
        background: linear-gradient(110deg, #8055c2, #416fc4);
        box-shadow: 0 10px 35px rgba(126, 87, 194, 0.4);
        color: #ffffff;
    }

    audio {
        width: 100%;
    }

    @keyframes fadeUp {
        from {
            opacity: 0;
            transform: translateY(25px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes cakeFloat {
        0%, 100% {
            transform: translateY(0);
        }
        50% {
            transform: translateY(-12px);
        }
    }

    @keyframes glow {
        0%, 100% {
            text-shadow: 0 0 10px rgba(210, 170, 255, 0.3);
        }
        50% {
            text-shadow: 0 0 30px rgba(210, 170, 255, 0.8);
        }
    }

    .glow-text {
        animation: glow 2.5s ease-in-out infinite;
    }

    .footer {
        text-align: center;
        color: #777991;
        font-size: 12px;
        letter-spacing: 2px;
        padding: 35px 0 10px 0;
    }

    @media (max-width: 640px) {
        .block-container {
            padding-left: 15px;
            padding-right: 15px;
        }

        .subtitle {
            font-size: 11px;
            letter-spacing: 2px;
        }

        .glass-card {
            padding: 20px;
        }
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# FLOATING PARTICLES
# =========================================================

components.html(
    """
    <div id="particles"></div>

    <style>
    #particles {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        z-index: 0;
        overflow: hidden;
    }

    .particle {
        position: absolute;
        bottom: -30px;
        width: 4px;
        height: 4px;
        border-radius: 50%;
        background: #d6b5ff;
        opacity: 0.65;
        animation: floatParticle linear infinite;
    }

    @keyframes floatParticle {
        0% {
            transform: translateY(0) translateX(0);
            opacity: 0;
        }
        15% {
            opacity: 0.7;
        }
        85% {
            opacity: 0.5;
        }
        100% {
            transform: translateY(-110vh) translateX(70px);
            opacity: 0;
        }
    }
    </style>

    <script>
    const container = document.getElementById("particles");

    for (let i = 0; i < 35; i++) {
        const particle = document.createElement("div");
        particle.className = "particle";
        particle.style.left = Math.random() * 100 + "%";
        particle.style.animationDuration = (8 + Math.random() * 12) + "s";
        particle.style.animationDelay = Math.random() * 8 + "s";
        container.appendChild(particle);
    }
    </script>
    """,
    height=0
)


# =========================================================
# COMMON FUNCTIONS
# =========================================================

def go_to(page):
    st.session_state.page = page
    st.rerun()


def render_footer():
    st.markdown(
        """
        <div class="footer">
            MADE WITH ❤️ FOR A VERY SPECIAL BROTHER
            <br><br>
            CHAPTER 23 · 17 DECEMBER 2026
        </div>
        """,
        unsafe_allow_html=True
    )


def render_music_player():
    st.markdown(
        """
        <div class="glass-card">
            <h3 style="text-align:center; color:#ead8ff;">
                🎵 A LITTLE MUSIC FOR YOUR SPECIAL DAY
            </h3>
            <p style="text-align:center; color:#aaaac3;">
                Play your favourite birthday music.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if MUSIC.is_file():
        st.audio(str(MUSIC), format="audio/mp3")
    else:
        st.warning(
            "Music file not found. Check that "
            "assets/birthday_music.mp3 exists in GitHub."
        )


def render_gallery_photo(index):
    photo = PHOTOS[index]

    captions = [
        "A memory worth keeping ✨",
        "Moments that make life beautiful 💜",
        "A smile that says everything 😊",
        "Another unforgettable memory 🌟",
        "The journey continues 🚀",
    ]

    if photo.is_file():
        st.image(str(photo), use_container_width=True)
        st.markdown(
            f'<div class="gallery-caption">{captions[index]}</div>',
            unsafe_allow_html=True
        )
    else:
        st.error(f"Photo not found: assets/{photo.name}")


# =========================================================
# WELCOME SCREEN
# =========================================================

def welcome_page():

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="welcome-card">

            <div class="eyebrow">
                A SPECIAL DAY · A SPECIAL PERSON
            </div>

            <div style="font-size:55px; margin-bottom:15px;">
                ✨ 🎂 ✨
            </div>

            <div class="subtitle">IT'S YOUR DAY!</div>

            <h1 class="main-title">CHAPTER 23</h1>

            <div class="subtitle">
                23 YEARS OF MEMORIES, DREAMS & ADVENTURES.
            </div>

            <div class="birthday-date">
                17 · DECEMBER · 2026
            </div>

            <p class="welcome-description">
                A new chapter begins. A new year of dreams,
                opportunities, laughter and unforgettable memories.
                Today, the spotlight belongs entirely to you.
            </p>

            <div style="font-size:30px; margin-top:20px;">
                💜 💙 ✨
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    left, center, right = st.columns([1, 2, 1])

    with center:
        if st.button("UNLOCK YOUR SURPRISE ✨", key="welcome_next"):
            go_to("message")

    render_footer()


# =========================================================
# BIRTHDAY MESSAGE SCREEN
# =========================================================

def message_page():

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="eyebrow">A MESSAGE FROM THE HEART</div>

        <h1 class="section-title">
            To My Wonderful Brother 💜
        </h1>

        <p class="section-description">
            Some relationships are gifts that make life special.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="message-card">

            <div style="text-align:center; font-size:40px;">
                💌
            </div>

            <div class="message-text">
                Life gives us many relationships, but having a
                brother like you is something truly special.

                <br><br>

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
            </div>

            <div class="message-signature">
                Happy 23rd Birthday, Brother! ❤️
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    render_music_player()

    st.markdown("<br>", unsafe_allow_html=True)

    left, center, right = st.columns([1, 2, 1])

    with left:
        if st.button("← BACK"):
            go_to("welcome")

    with center:
        if st.button("EXPLORE OUR MEMORIES 📸"):
            go_to("gallery")

    with right:
        if st.button("SKIP →"):
            go_to("celebration")

    render_footer()


# =========================================================
# PHOTO GALLERY SCREEN
# =========================================================

def gallery_page():

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="eyebrow">THE BEAUTIFUL JOURNEY</div>

        <h1 class="section-title">
            Memories That Last Forever 📸
        </h1>

        <p class="section-description">
            Every picture has a story. Every memory has a special place.
        </p>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2, gap="large")

    with col1:
        for index in [0, 2, 4]:
            render_gallery_photo(index)

    with col2:
        for index in [1, 3]:
            render_gallery_photo(index)

    st.markdown("<br>", unsafe_allow_html=True)

    left, center, right = st.columns([1, 2, 1])

    with left:
        if st.button("← BACK"):
            go_to("message")

    with center:
        if st.button("LET'S CELEBRATE 🎂"):
            go_to("celebration")

    with right:
        if st.button("SKIP →"):
            go_to("final")

    render_footer()


# =========================================================
# CELEBRATION SCREEN
# =========================================================

def celebration_page():

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="eyebrow">
            THE MOMENT WE'VE BEEN WAITING FOR
        </div>

        <h1 class="section-title glow-text">
            Make a Wish! 🎉
        </h1>

        <p class="section-description">
            One cake. Twenty-three candles. Countless beautiful dreams.
        </p>

        <div class="cake-area">
            <div class="cake">🎂</div>
            <div class="cake-number">23</div>
            <div class="cake-caption">
                YEARS OF LIFE · LOVE · MEMORIES
            </div>
        </div>

        <div style="text-align:center; font-size:35px;">
            🎈 🎊 🥳 🎊 🎈
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("🎉 LET'S CELEBRATE!", key="celebrate_button"):
        st.session_state.celebrated = True
        st.balloons()
        st.snow()

    if st.session_state.celebrated:
        st.markdown(
            """
            <div class="glass-card">
                <h2 style="text-align:center; color:#f4d88c;">
                    🎉 HAPPY BIRTHDAY! 🎉
                </h2>

                <p style="text-align:center; color:#e5dff3; font-size:18px;">
                    Make a wish, chase your dreams and enjoy every moment.
                    This is YOUR year!
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    render_music_player()

    st.markdown("<br>", unsafe_allow_html=True)

    left, center, right = st.columns([1, 2, 1])

    with left:
        if st.button("← BACK"):
            go_to("gallery")

    with center:
        if st.button("OPEN YOUR FINAL SURPRISE ❤️"):
            go_to("final")

    with right:
        if st.button("SKIP →"):
            go_to("final")

    render_footer()


# =========================================================
# FINAL SURPRISE SCREEN
# =========================================================

def final_page():

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="eyebrow">A NEW CHAPTER BEGINS</div>

        <h1 class="final-title">
            HAPPY BIRTHDAY,<br>
            BROTHER! ❤️
        </h1>

        <div class="cake-area">
            <div style="font-size:75px;">
                🎂 🎉 🥳
            </div>
        </div>

        <div class="final-message">
            23 is not just another number. It's another chapter,
            another opportunity and another beautiful beginning.

            <br><br>

            May this year bring you closer to every dream you
            have ever imagined. Keep growing, keep achieving
            and keep making memories.

            <br><br>

            No matter how old we get, you'll always be my
            brother, my friend and someone I'll always stand beside.
        </div>

        <h2 style="
            text-align:center;
            color:#e9ca82;
            font-family:'Playfair Display',serif;
            letter-spacing:3px;
            font-size:clamp(20px,4vw,30px);
        ">
            CHEERS TO 23 YEARS! 🥂
        </h2>

        <p style="
            text-align:center;
            color:#b8a9d8;
            letter-spacing:4px;
            font-size:13px;
        ">
            THE BEST IS YET TO COME.
        </p>

        <div style="text-align:center; font-size:35px; margin-top:30px;">
            💜 💙 ✨ ❤️ ✨ 💙 💜
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    render_music_player()

    st.markdown("<br>", unsafe_allow_html=True)

    left, center, right = st.columns([1, 2, 1])

    with center:
        if st.button("↻ RELIVE THE SURPRISE"):
            st.session_state.celebrated = False
            go_to("welcome")

    render_footer()


# =========================================================
# MAIN PAGE ROUTER
# =========================================================

if st.session_state.page == "welcome":
    welcome_page()

elif st.session_state.page == "message":
    message_page()

elif st.session_state.page == "gallery":
    gallery_page()

elif st.session_state.page == "celebration":
    celebration_page()

elif st.session_state.page == "final":
    final_page()

else:
    st.session_state.page = "welcome"
    st.rerun()
