
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Chapter 23 | Happy Birthday",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# 2. ASSET PATHS
# ============================================================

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

# ============================================================
# 3. SESSION STATE
# ============================================================

if "page" not in st.session_state:
    st.session_state.page = "welcome"

if "celebrated" not in st.session_state:
    st.session_state.celebrated = False


# ============================================================
# 4. RESPONSIVE DESIGN - CSS
# ============================================================

st.markdown(
    """
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Inter:wght@300;400;500;600;700;800&family=Playfair+Display:wght@400;500;600;700&display=swap');

    /* ---------------- GLOBAL ---------------- */

    html {
        scroll-behavior: smooth;
    }

    .stApp {
        background:
            radial-gradient(
                ellipse at 10% 10%,
                rgba(100, 48, 170, 0.24),
                transparent 38%
            ),
            radial-gradient(
                ellipse at 90% 15%,
                rgba(32, 90, 190, 0.20),
                transparent 38%
            ),
            radial-gradient(
                ellipse at 50% 100%,
                rgba(190, 135, 40, 0.10),
                transparent 40%
            ),
            #080914;

        color: #ffffff;
        font-family: 'Inter', sans-serif;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    #MainMenu,
    footer,
    [data-testid="stDecoration"] {
        visibility: hidden;
    }

    .block-container {
        max-width: 1150px;
        padding: 2rem 3rem 4rem 3rem;
    }

    /* ---------------- TYPOGRAPHY ---------------- */

    .eyebrow {
        color: #e2c47e;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 5px;
        text-align: center;
        text-transform: uppercase;
        margin-bottom: 20px;
    }

    .main-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(48px, 8vw, 105px);
        font-weight: 700;
        line-height: 1.1;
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

        margin: 15px 0;
    }

    .subtitle {
        color: #c7c5dd;
        font-size: 15px;
        letter-spacing: 4px;
        text-align: center;
        line-height: 1.9;
    }

    .section-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(32px, 5vw, 55px);
        font-weight: 600;
        color: #f4eaff;
        text-align: center;
        line-height: 1.3;
        margin-bottom: 15px;
    }

    .section-description {
        color: #aaaac3;
        text-align: center;
        font-size: 15px;
        line-height: 1.9;
        margin: 0 auto 35px auto;
        max-width: 700px;
    }

    /* ---------------- WELCOME ---------------- */

    .welcome-card {
        position: relative;
        overflow: hidden;
        text-align: center;

        padding: 65px 25px 50px 25px;

        border: 1px solid rgba(255,255,255,0.13);
        border-radius: 30px;

        background: linear-gradient(
            145deg,
            rgba(255,255,255,0.075),
            rgba(255,255,255,0.015)
        );

        box-shadow: 0 20px 80px rgba(0,0,0,0.30);

        backdrop-filter: blur(15px);

        animation: fadeUp 1.1s ease;
    }

    .welcome-card::before {
        content: "";
        position: absolute;
        top: -100px;
        left: 50%;
        transform: translateX(-50%);

        width: 350px;
        height: 250px;

        background: rgba(139, 92, 246, 0.12);
        filter: blur(90px);
        border-radius: 50%;

        pointer-events: none;
    }

    .birthday-date {
        color: #e8ca81;
        font-size: 13px;
        font-weight: 600;
        letter-spacing: 5px;
        margin-top: 25px;
        text-align: center;
    }

    .welcome-description {
        max-width: 650px;
        margin: 25px auto;
        color: #c6c5d9;
        font-size: 16px;
        line-height: 2;
        text-align: center;
    }

    .welcome-symbols {
        font-size: 30px;
        margin-top: 25px;
    }

    /* ---------------- GLASS CARDS ---------------- */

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

    /* ---------------- MESSAGE ---------------- */

    .message-card {
        background: linear-gradient(
            145deg,
            rgba(116,77,170,0.19),
            rgba(35,69,135,0.13)
        );

        border: 1px solid rgba(202,176,255,0.22);
        border-radius: 26px;

        padding: clamp(25px, 5vw, 55px);

        box-shadow: 0 20px 60px rgba(0,0,0,0.25);
    }

    .message-text {
        font-family: 'Cormorant Garamond', serif;
        font-size: clamp(21px, 3vw, 29px);
        line-height: 1.8;
        color: #e8e4f4;
        text-align: center;
    }

    .message-signature {
        color: #e5c779;
        text-align: center;
        font-family: 'Playfair Display', serif;
        font-size: clamp(20px, 3vw, 26px);
        margin-top: 30px;
    }

    /* ---------------- GALLERY ---------------- */

    .gallery-heading {
        font-family: 'Playfair Display', serif;
        color: #e8d9ff;
        text-align: center;
        font-size: 20px;
        margin: 12px 0 25px 0;
    }

    [data-testid="stImage"] img {
        border-radius: 18px;
        border: 1px solid rgba(255,255,255,0.15);
        box-shadow: 0 12px 35px rgba(0,0,0,0.30);
        transition: transform 0.3s ease;
    }

    .gallery-caption {
        text-align: center;
        color: #d8c9f5;
        font-family: 'Cormorant Garamond', serif;
        font-size: 21px;
        margin-top: 10px;
        margin-bottom: 25px;
    }

    /* ---------------- CAKE ---------------- */

    .cake-area {
        text-align: center;
        padding: 25px 10px;
    }

    .cake {
        font-size: clamp(90px, 16vw, 155px);
        display: inline-block;

        filter: drop-shadow(
            0 0 25px rgba(255,183,74,0.45)
        );

        animation: cakeFloat 3s ease-in-out infinite;
    }

    .cake-number {
        font-family: 'Playfair Display', serif;
        font-size: clamp(75px, 13vw, 125px);
        font-weight: 700;

        background: linear-gradient(
            120deg,
            #f8d77b,
            #ffffff,
            #b89aff
        );

        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;

        text-align: center;
        line-height: 1.1;
        margin: 10px 0;
    }

    .cake-caption {
        color: #d0c6e9;
        font-size: 13px;
        letter-spacing: 3px;
        text-align: center;
    }

    /* ---------------- FINAL SCREEN ---------------- */

    .final-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(42px, 8vw, 90px);
        font-weight: 700;
        line-height: 1.2;
        text-align: center;

        background: linear-gradient(
            120deg,
            #ffffff,
            #e4b9ff,
            #f5d68d
        );

        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;

        animation: fadeUp 1.5s ease;
    }

    .final-message {
        text-align: center;
        max-width: 720px;
        margin: 25px auto;
        color: #c7c6d9;
        font-size: 17px;
        line-height: 2;
    }

    .final-subtitle {
        text-align: center;
        color: #e9ca82;
        font-family: 'Playfair Display', serif;
        letter-spacing: 3px;
        font-size: clamp(20px, 4vw, 30px);
    }

    /* ---------------- BUTTONS ---------------- */

    .stButton > button {
        width: 100%;
        min-height: 50px;

        border-radius: 50px;
        border: 1px solid rgba(229,199,121,0.65);

        background: linear-gradient(
            110deg,
            #6843a5,
            #3158a4
        );

        color: #ffffff;
        font-weight: 700;
        font-size: 13px;
        letter-spacing: 1px;

        transition: all 0.3s ease;

        box-shadow: 0 8px 25px rgba(73,57,155,0.25);
    }

    .stButton > button:hover {
        transform: translateY(-3px);
        border-color: #f4d98e;

        background: linear-gradient(
            110deg,
            #8055c2,
            #416fc4
        );

        box-shadow: 0 10px 35px rgba(126,87,194,0.4);
        color: #ffffff;
    }

    .stButton > button:focus {
        color: #ffffff;
        border-color: #f4d98e;
    }

    /* ---------------- MUSIC ---------------- */

    audio {
        width: 100%;
        border-radius: 15px;
    }

    /* ---------------- FOOTER ---------------- */

    .footer {
        text-align: center;
        color: #777991;
        font-size: 11px;
        letter-spacing: 2px;
        line-height: 2;
        padding: 35px 0 10px 0;
    }

    /* ---------------- ANIMATIONS ---------------- */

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
            text-shadow: 0 0 10px rgba(210,170,255,0.3);
        }

        50% {
            text-shadow: 0 0 30px rgba(210,170,255,0.8);
        }
    }

    .glow-text {
        animation: glow 2.5s ease-in-out infinite;
    }

    /* ==================================================
       MOBILE RESPONSIVENESS
       ================================================== */

    @media screen and (max-width: 768px) {

        .block-container {
            padding: 1.2rem 1rem 3rem 1rem;
        }

        .welcome-card {
            padding: 40px 18px 35px 18px;
            border-radius: 22px;
        }

        .main-title {
            font-size: clamp(42px, 11vw, 70px);
            letter-spacing: 0;
        }

        .subtitle {
            font-size: 12px;
            letter-spacing: 2px;
            line-height: 1.8;
        }

        .eyebrow {
            font-size: 10px;
            letter-spacing: 3px;
            line-height: 1.8;
        }

        .birthday-date {
            font-size: 11px;
            letter-spacing: 3px;
        }

        .welcome-description {
            font-size: 14px;
            line-height: 1.8;
        }

        .section-title {
            font-size: 34px;
        }

        .section-description {
            font-size: 13px;
        }

        .message-card {
            padding: 25px 18px;
            border-radius: 20px;
        }

        .message-text {
            font-size: 22px;
            line-height: 1.7;
        }

        .glass-card {
            padding: 20px;
        }

        .gallery-caption {
            font-size: 19px;
        }

        .final-message {
            font-size: 15px;
            padding: 0 5px;
        }

        .stButton > button {
            min-height: 48px;
            font-size: 12px;
        }

        .footer {
            font-size: 10px;
            letter-spacing: 1px;
        }
    }

    /* SMALL PHONES */

    @media screen and (max-width: 480px) {

        .block-container {
            padding-left: 0.75rem;
            padding-right: 0.75rem;
        }

        .welcome-card {
            padding: 35px 14px;
        }

        .main-title {
            font-size: 43px;
        }

        .subtitle {
            font-size: 10px;
            letter-spacing: 1.5px;
        }

        .eyebrow {
            font-size: 9px;
            letter-spacing: 2px;
        }

        .section-title {
            font-size: 29px;
        }

        .message-text {
            font-size: 20px;
        }

        .cake {
            font-size: 95px;
        }

        .cake-number {
            font-size: 85px;
        }

        .final-title {
            font-size: 42px;
        }

        .stButton > button {
            font-size: 11px;
            letter-spacing: 0.5px;
        }
    }

    /* REDUCED MOTION ACCESSIBILITY */

    @media (prefers-reduced-motion: reduce) {
        *,
        *::before,
        *::after {
            animation-duration: 0.01ms !important;
            transition-duration: 0.01ms !important;
            scroll-behavior: auto !important;
        }
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 5. DECORATIVE FLOATING PARTICLES
# ============================================================

components.html(
    """
    <div id="birthday-particles"></div>

    <style>
    html, body {
        margin: 0;
        padding: 0;
        background: transparent;
        overflow: hidden;
    }

    #birthday-particles {
        position: fixed;
        inset: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        overflow: hidden;
    }

    .birthday-particle {
        position: absolute;
        bottom: -20px;
        width: 4px;
        height: 4px;
        border-radius: 50%;
        background: #d6b5ff;
        opacity: 0;
        animation: birthdayFloat linear infinite;
    }

    @keyframes birthdayFloat {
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
            transform: translateY(-100vh) translateX(60px);
            opacity: 0;
        }
    }
    </style>

    <script>
    const particleContainer =
        document.getElementById("birthday-particles");

    for (let i = 0; i < 30; i++) {
        const particle = document.createElement("div");

        particle.className = "birthday-particle";
        particle.style.left = Math.random() * 100 + "%";
        particle.style.animationDuration =
            (8 + Math.random() * 12) + "s";
        particle.style.animationDelay =
            Math.random() * 8 + "s";

        particleContainer.appendChild(particle);
    }
    </script>
    """,
    height=1
)


# ============================================================
# 6. COMMON FUNCTIONS
# ============================================================

def go_to(page):
    st.session_state.page = page
    st.rerun()


def render_footer():
    st.markdown(
        """
        <div class="footer">
            MADE WITH ❤️ FOR A VERY SPECIAL BROTHER
            <br>
            CHAPTER 23 · 17 DECEMBER 2026
        </div>
        """,
        unsafe_allow_html=True
    )


def render_music_player():
    st.markdown(
        """
        <div class="glass-card">
            <h3 style="
                text-align:center;
                color:#ead8ff;
                font-family:'Playfair Display',serif;
            ">
                🎵 A LITTLE MUSIC FOR YOUR SPECIAL DAY
            </h3>

            <p style="
                text-align:center;
                color:#aaaac3;
                font-size:14px;
            ">
                Your special birthday soundtrack.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if MUSIC.is_file():
        st.audio(str(MUSIC), format="audio/mp3")
    else:
        st.warning(
            "Music file not found. Please check "
            "assets/birthday_music.mp3 in your GitHub repository."
        )


def render_gallery_photo(index):

    photo = PHOTOS[index]

    captions = [
        "A memory worth keeping ✨",
        "Moments that make life beautiful 💜",
        "A smile that says everything 😊",
        "Another unforgettable memory 🌟",
        "The journey continues 🚀"
    ]

    if photo.is_file():

        st.image(
            str(photo),
            use_container_width=True
        )

        st.markdown(
            f"""
            <div class="gallery-caption">
                {captions[index]}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.error(
            f"Image missing: assets/{photo.name}"
        )


def render_navigation(back_page, next_page, next_label):

    left, center, right = st.columns(
        [1, 2, 1],
        gap="small"
    )

    with left:
        if st.button(
            "← BACK",
            key=f"back_{st.session_state.page}"
        ):
            go_to(back_page)

    with center:
        if st.button(
            next_label,
            key=f"next_{st.session_state.page}"
        ):
            go_to(next_page)

    with right:
        if st.button(
            "SKIP →",
            key=f"skip_{st.session_state.page}"
        ):
            go_to(next_page)


# ============================================================
# 7. WELCOME PAGE
# ============================================================

def welcome_page():

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="welcome-card">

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

            <div class="welcome-symbols">
                💜 💙 ✨
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    left, center, right = st.columns([1, 2, 1])

    with center:
        if st.button(
            "UNLOCK YOUR SURPRISE ✨",
            key="welcome_next"
        ):
            go_to("message")

    render_footer()


# ============================================================
# 8. BIRTHDAY MESSAGE PAGE
# ============================================================

def message_page():

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="eyebrow">
            A MESSAGE FROM THE HEART
        </div>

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

            <div style="
                text-align:center;
                font-size:42px;
                margin-bottom:20px;
            ">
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

    render_navigation(
        "welcome",
        "gallery",
        "EXPLORE OUR MEMORIES 📸"
    )

    render_footer()


# ============================================================
# 9. PHOTO GALLERY PAGE
# ============================================================

def gallery_page():

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="eyebrow">
            THE BEAUTIFUL JOURNEY
        </div>

        <h1 class="section-title">
            Memories That Last Forever 📸
        </h1>

        <p class="section-description">
            Every picture has a story.
            Every memory has a special place.
        </p>
        """,
        unsafe_allow_html=True
    )

    # Streamlit automatically stacks these columns
    # on narrow screens.

    col1, col2 = st.columns(2, gap="large")

    with col1:
        render_gallery_photo(0)
        render_gallery_photo(2)
        render_gallery_photo(4)

    with col2:
        render_gallery_photo(1)
        render_gallery_photo(3)

    st.markdown("<br>", unsafe_allow_html=True)

    render_navigation(
        "message",
        "celebration",
        "LET'S CELEBRATE 🎂"
    )

    render_footer()


# ============================================================
# 10. CELEBRATION PAGE
# ============================================================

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
            One cake. Twenty-three candles.
            Countless beautiful dreams.
        </p>

        <div class="cake-area">

            <div class="cake">
                🎂
            </div>

            <div class="cake-number">
                23
            </div>

            <div class="cake-caption">
                YEARS OF LIFE · LOVE · MEMORIES
            </div>

        </div>

        <div style="
            text-align:center;
            font-size:35px;
            margin:20px 0;
        ">
            🎈 🎊 🥳 🎊 🎈
        </div>
        """,
        unsafe_allow_html=True
    )

    left, center, right = st.columns([1, 2, 1])

    with center:

        if st.button(
            "🎉 LET'S CELEBRATE!",
            key="celebrate_button"
        ):
            st.session_state.celebrated = True
            st.balloons()
            st.snow()

    if st.session_state.celebrated:

        st.markdown(
            """
            <div class="glass-card">

                <h2 style="
                    text-align:center;
                    color:#f4d88c;
                    font-family:'Playfair Display',serif;
                ">
                    🎉 HAPPY BIRTHDAY! 🎉
                </h2>

                <p style="
                    text-align:center;
                    color:#e5dff3;
                    font-size:17px;
                    line-height:1.8;
                ">
                    Make a wish, chase your dreams and enjoy
                    every moment. This is YOUR year!
                </p>

            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    render_music_player()

    st.markdown("<br>", unsafe_allow_html=True)

    render_navigation(
        "gallery",
        "final",
        "OPEN YOUR FINAL SURPRISE ❤️"
    )

    render_footer()


# ============================================================
# 11. FINAL SURPRISE PAGE
# ============================================================

def final_page():

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="eyebrow">
            A NEW CHAPTER BEGINS
        </div>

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

        <h2 class="final-subtitle">
            CHEERS TO 23 YEARS! 🥂
        </h2>

        <p style="
            text-align:center;
            color:#b8a9d8;
            letter-spacing:4px;
            font-size:13px;
            line-height:2;
        ">
            THE BEST IS YET TO COME.
        </p>

        <div style="
            text-align:center;
            font-size:35px;
            margin-top:30px;
        ">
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
        if st.button(
            "↻ RELIVE THE SURPRISE",
            key="restart_button"
        ):
            st.session_state.celebrated = False
            go_to("welcome")

    render_footer()


# ============================================================
# 12. MAIN PAGE ROUTER
# ============================================================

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
