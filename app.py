"""
Happy Birthday, Vyasa  -  an interactive birthday experience
-------------------------------------------------------------
Folder layout:

    your_project/
    ├── app.py                  (this file)
    ├── requirements.txt        (streamlit + pillow)
    └── assets/
        ├── photo1.jpeg ... photo5.jpeg   (any number of photo*.jpg / .jpeg / .png / .webp)
        └── birthday_music.mp3

Run:  streamlit run app.py
"""

import base64
import io
import json
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components
from PIL import Image, ImageOps

# =========================================================
# 1. EDIT YOUR DETAILS HERE
# =========================================================

CONFIG = {
    "first_name": "Vyasa",
    "full_name": "H Vyasa Raja Rao",
    "from_name": "Sripada",            # who is sending the wishes
    "dob": [2004, 12, 17],             # year, month, day
    "birthday_month": 12,
    "birthday_day": 17,
    "message": [
        "Life gives us many relationships, but having a brother like you is something truly special. "
        "Through every laugh, every fight, every memory and every moment, you have been a part of my journey.",
        "As you begin a new chapter, I wish you endless happiness, the courage to chase your dreams, "
        "the strength to beat every challenge, and success in everything you do.",
        "Never stop smiling. Never stop dreaming. Always keep shining.",
    ],
    "captions": [
        "A memory worth keeping forever 💜",
        "Moments that make life beautiful ✨",
        "The smiles we will always remember 💙",
        "Together through every chapter ❤️",
        "More memories, more adventures ahead 🌟",
    ],
    "wishes": [
        "May your smile stay as big as your dreams.",
        "May every goal you chase turn into a story you are proud of.",
        "May your health be strong and your mind always peaceful.",
        "May you meet people who bring out the best in you.",
        "May hard days teach you and good days reward you.",
        "May your hard work always get the result it deserves.",
        "May you never run out of reasons to laugh.",
        "May you find courage whenever you feel afraid.",
        "May your money grow and your worries shrink.",
        "May you always have time for the people you love.",
        "May every exam, interview and challenge go your way.",
        "May you stay curious and keep learning forever.",
        "May you travel to places that make your heart wide open.",
        "May your friendships be loyal and your enemies be few.",
        "May you always be kind, even when it is hard.",
        "May your confidence grow louder than your doubts.",
        "May you find happiness in small things too.",
        "May this year bring you the surprise you have been waiting for.",
        "May you never forget how far you have come.",
        "May you always know that home is behind you, cheering.",
        "May you become the person your younger self admired.",
        "And finally: may every wish you made today come true. 🎂",
    ],
}

# =========================================================
# 2. PAGE SETUP (hides Streamlit chrome, makes the app full-screen)
# =========================================================

st.set_page_config(
    page_title=f"Happy Birthday {CONFIG['first_name']} 🎂",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
<style>
#MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stHeader"], [data-testid="stStatusWidget"] { display: none !important; }
html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] { background: #050713 !important; }
.block-container, [data-testid="stMainBlockContainer"] { padding: 0 !important; max-width: 100% !important; }
/* make the experience fill the whole phone / desktop screen */
.stApp iframe {
    position: fixed !important; top: 0; left: 0;
    width: 100vw !important; height: 100vh !important; height: 100dvh !important;
    border: 0 !important; z-index: 999;
}
</style>
""",
    unsafe_allow_html=True,
)

# =========================================================
# 3. LOAD PHOTOS + MUSIC (embedded so autoplay and mobile work smoothly)
# =========================================================

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"


@st.cache_data(show_spinner=False)
def load_photos():
    exts = {".jpg", ".jpeg", ".png", ".webp"}
    files = sorted(p for p in ASSETS.glob("photo*") if p.suffix.lower() in exts)
    out = []
    for p in files:
        try:
            img = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
            img.thumbnail((1100, 1100))          # keeps the page light on mobile data
            buf = io.BytesIO()
            img.save(buf, "JPEG", quality=82, optimize=True)
            out.append("data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode())
        except Exception:
            continue
    return out


@st.cache_data(show_spinner=False)
def load_music():
    path = ASSETS / "birthday_music.mp3"
    if not path.exists():
        mp3s = sorted(ASSETS.glob("*.mp3"))
        if not mp3s:
            return ""
        path = mp3s[0]
    return "data:audio/mpeg;base64," + base64.b64encode(path.read_bytes()).decode()


def js_json(obj):
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


# =========================================================
# 4. THE EXPERIENCE (HTML + CSS + JS)
# =========================================================

HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700;800&family=DM+Sans:wght@300;400;500;700&family=Playfair+Display:ital,wght@0,600;1,500&display=swap" rel="stylesheet">
<style>
:root{
  --gold:#f4d58d; --lav:#d5b4ff; --sky:#7cc8ff; --pink:#ff9ad5;
  --text:#e4e5f3; --muted:#a9afcf;
}
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}
html,body{height:100%;background:#050713;color:#fff;font-family:'DM Sans',sans-serif;overflow:hidden}
canvas{position:fixed;inset:0;width:100%;height:100%;pointer-events:none}
#bg{z-index:0}
#fx{z-index:50}

/* ---------- scroll container ---------- */
#scroller{
  position:fixed;inset:0;overflow-y:auto;overflow-x:hidden;z-index:1;
  -webkit-overflow-scrolling:touch;scroll-behavior:smooth;
  background:
    radial-gradient(circle at 15% 10%,rgba(80,40,160,.45),transparent 40%),
    radial-gradient(circle at 90% 85%,rgba(20,80,160,.4),transparent 40%);
}
section{
  min-height:100vh;min-height:100dvh;
  display:flex;flex-direction:column;align-items:center;justify-content:center;
  padding:max(56px,env(safe-area-inset-top)) 20px max(56px,env(safe-area-inset-bottom));
  text-align:center;position:relative;
}
.wrap{width:100%;max-width:900px;margin:0 auto}
.rv{opacity:0;transform:translateY(34px);transition:opacity 1s ease,transform 1s ease}
.rv.in{opacity:1;transform:none}
.eyebrow{font-size:11px;letter-spacing:5px;color:var(--lav);font-weight:700;margin-bottom:18px}
h2{font-family:'Cinzel',serif;font-size:clamp(26px,6vw,44px);color:#eadfff;letter-spacing:2px;margin-bottom:10px}
.sub{color:var(--muted);font-size:15px;margin-bottom:28px;line-height:1.6}
.grad{background:linear-gradient(90deg,#fff,var(--lav),var(--sky),var(--gold),#fff);background-size:250% auto;
  -webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;animation:shine 6s linear infinite}
@keyframes shine{to{background-position:250% center}}
.card{background:linear-gradient(145deg,rgba(255,255,255,.09),rgba(255,255,255,.025));
  border:1px solid rgba(200,180,255,.22);border-radius:24px;padding:28px;backdrop-filter:blur(14px);
  -webkit-backdrop-filter:blur(14px);box-shadow:0 20px 60px rgba(0,0,0,.35)}

/* ---------- gate ---------- */
#gate{position:fixed;inset:0;z-index:100;display:flex;flex-direction:column;align-items:center;justify-content:center;
  background:radial-gradient(circle at 50% 40%,#1b1146,#050713 70%);padding:24px;text-align:center;
  transition:opacity 1s ease,visibility 1s}
#gate.gone{opacity:0;visibility:hidden}
.gift{font-size:clamp(90px,24vw,130px);cursor:pointer;animation:bounce 1.6s ease-in-out infinite;
  filter:drop-shadow(0 0 30px rgba(190,140,255,.7));position:relative;user-select:none;background:none;border:0}
.gift::after{content:"";position:absolute;inset:-18px;border-radius:50%;border:2px solid rgba(213,180,255,.5);
  animation:ring 1.8s ease-out infinite}
@keyframes bounce{0%,100%{transform:translateY(0) rotate(-3deg)}50%{transform:translateY(-16px) rotate(3deg)}}
@keyframes ring{from{transform:scale(.7);opacity:1}to{transform:scale(1.5);opacity:0}}
#gate h1{font-family:'Cinzel',serif;font-size:clamp(22px,6vw,34px);letter-spacing:3px;margin:28px 0 8px}
#gate p{color:var(--muted);letter-spacing:3px;font-size:12px}
.tap{margin-top:26px;padding:14px 34px;border-radius:40px;border:1px solid rgba(213,180,255,.6);
  background:rgba(153,100,255,.2);color:#fff;font-size:14px;letter-spacing:3px;font-weight:700;cursor:pointer;
  animation:pulse 2s infinite;font-family:inherit}
@keyframes pulse{0%,100%{box-shadow:0 0 0 0 rgba(190,140,255,.5)}50%{box-shadow:0 0 0 14px rgba(190,140,255,0)}}

/* ---------- music button ---------- */
#mute{position:fixed;top:max(14px,env(safe-area-inset-top));right:14px;z-index:90;width:46px;height:46px;border-radius:50%;
  border:1px solid rgba(213,180,255,.5);background:rgba(20,15,50,.7);color:#fff;font-size:20px;cursor:pointer;
  display:none;align-items:center;justify-content:center;backdrop-filter:blur(8px)}
#mute.show{display:flex}

/* ---------- hero ---------- */
.big-name{font-family:'Cinzel',serif;font-weight:800;line-height:1.15;letter-spacing:3px;font-size:clamp(40px,11vw,96px);margin:6px 0}
.hb{font-family:'Playfair Display',serif;font-style:italic;color:var(--gold);font-size:clamp(20px,5vw,30px)}
.date-pill{display:inline-block;margin:22px 0;padding:10px 22px;color:var(--gold);letter-spacing:5px;font-size:13px;
  border-top:1px solid rgba(244,213,141,.45);border-bottom:1px solid rgba(244,213,141,.45)}
.countdown{margin-top:6px;color:var(--lav);font-size:14px;letter-spacing:2px;min-height:22px}
.countdown b{color:#fff;font-family:'Cinzel',serif;font-size:20px;letter-spacing:3px}
.scrollhint{position:absolute;bottom:max(22px,env(safe-area-inset-bottom));left:50%;transform:translateX(-50%);
  color:var(--muted);font-size:11px;letter-spacing:4px;animation:nudge 2s infinite}
@keyframes nudge{0%,100%{transform:translate(-50%,0)}50%{transform:translate(-50%,8px)}}

/* ---------- live life counter ---------- */
.stats{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;margin-top:10px}
@media(min-width:700px){.stats{grid-template-columns:repeat(4,1fr)}}
.stat{padding:22px 10px}
.stat .n{font-family:'Cinzel',serif;font-weight:700;font-size:clamp(20px,5vw,30px);
  background:linear-gradient(90deg,var(--gold),var(--pink),var(--sky));-webkit-background-clip:text;background-clip:text;
  -webkit-text-fill-color:transparent;word-break:break-all}
.stat .l{margin-top:8px;color:var(--muted);font-size:11px;letter-spacing:3px}

/* ---------- message ---------- */
.to{font-family:'Playfair Display',serif;font-style:italic;color:var(--gold);font-size:clamp(22px,5vw,28px);margin-bottom:18px}
.msg p{color:var(--text);font-size:clamp(15px,3.8vw,18px);line-height:1.9;margin-bottom:16px;min-height:1em}
.caret::after{content:"▍";color:var(--lav);animation:blink 1s steps(2) infinite}
@keyframes blink{50%{opacity:0}}
.hint{color:var(--muted);font-size:11px;letter-spacing:2px;margin-top:8px}

/* ---------- gallery ---------- */
.rail{display:flex;gap:22px;overflow-x:auto;scroll-snap-type:x mandatory;padding:26px 8vw 34px;width:100vw;
  -webkit-overflow-scrolling:touch;scrollbar-width:none}
.rail::-webkit-scrollbar{display:none}
.polaroid{flex:0 0 min(72vw,330px);scroll-snap-align:center;background:#fdfbff;color:#2a1f4a;padding:12px 12px 16px;
  border-radius:6px;box-shadow:0 18px 40px rgba(0,0,0,.5);transition:transform .4s;cursor:pointer}
.polaroid:nth-child(odd){transform:rotate(-2.5deg)}
.polaroid:nth-child(even){transform:rotate(2.5deg)}
.polaroid:hover{transform:rotate(0) scale(1.03)}
.polaroid img,.polaroid .ph{width:100%;aspect-ratio:4/5;object-fit:cover;display:block;border-radius:3px;background:#e8dcff}
.polaroid .ph{display:flex;align-items:center;justify-content:center;padding:14px;font-size:13px;color:#6a5a99}
.polaroid figcaption{font-family:'Playfair Display',serif;font-style:italic;font-size:15px;padding-top:12px}
#lightbox{position:fixed;inset:0;z-index:95;background:rgba(5,7,19,.94);display:none;align-items:center;justify-content:center;padding:16px}
#lightbox.show{display:flex}
#lightbox img{max-width:100%;max-height:92vh;max-height:92dvh;border-radius:10px;box-shadow:0 0 60px rgba(150,100,255,.4)}

/* ---------- 22 wishes ---------- */
.orbs{display:grid;grid-template-columns:repeat(auto-fit,minmax(54px,1fr));gap:12px;max-width:560px;margin:0 auto 22px}
.orb{aspect-ratio:1;border-radius:50%;border:1px solid rgba(213,180,255,.45);background:rgba(153,100,255,.14);color:#fff;
  font-family:'Cinzel',serif;font-weight:700;font-size:17px;cursor:pointer;transition:all .3s}
.orb:hover{transform:scale(1.1)}
.orb.open{background:linear-gradient(135deg,var(--gold),var(--pink));color:#2a1040;border-color:transparent;box-shadow:0 0 18px rgba(244,213,141,.5)}
#wishBox{min-height:110px;display:flex;align-items:center;justify-content:center;font-family:'Playfair Display',serif;
  font-style:italic;font-size:clamp(18px,4.6vw,24px);color:var(--gold);line-height:1.6}
#wishBox.pop{animation:pop .5s ease}
@keyframes pop{from{opacity:0;transform:scale(.85)}to{opacity:1;transform:none}}
.progress{color:var(--muted);letter-spacing:3px;font-size:12px;margin-top:10px}

/* ---------- cake ---------- */
.cake{position:relative;width:min(300px,78vw);margin:30px auto 10px}
.candles{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 7px;padding:0 10px;min-height:70px;align-items:flex-end}
.candle{width:9px;height:30px;border-radius:3px;background:repeating-linear-gradient(135deg,#fff 0 5px,#ff9ad5 5px 10px);
  position:relative;cursor:pointer}
.flame{position:absolute;left:50%;bottom:100%;width:10px;height:17px;margin-left:-5px;margin-bottom:2px;
  border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:radial-gradient(circle at 50% 70%,#fff6c4,#ffb23e 60%,#ff6a00);
  box-shadow:0 0 12px 3px rgba(255,170,60,.7);animation:flick .25s infinite alternate;transform-origin:50% 100%;transition:opacity .3s,transform .3s}
.candle:nth-child(3n) .flame{animation-duration:.33s}
.candle:nth-child(3n+1) .flame{animation-duration:.21s}
@keyframes flick{from{transform:scale(1,1) rotate(-3deg)}to{transform:scale(.88,1.1) rotate(3deg)}}
.candle.out .flame{opacity:0;transform:scale(.2)}
.candle.out::before{content:"";position:absolute;left:50%;bottom:100%;width:3px;height:14px;margin-left:-1px;border-radius:3px;
  background:rgba(255,255,255,.35);animation:smoke 1.6s ease-out forwards}
@keyframes smoke{from{opacity:.8;transform:translateY(0)}to{opacity:0;transform:translateY(-34px) scaleX(2)}}
.tier{height:46px;border-radius:12px;margin:0 auto;background:linear-gradient(#ffd6ec,#ff9ad5);box-shadow:inset 0 -8px 0 rgba(255,255,255,.35)}
.tier.t1{width:60%;border-radius:12px 12px 0 0}
.tier.t2{width:82%;background:linear-gradient(#e9d4ff,#b98aff);border-radius:0}
.tier.t3{width:100%;background:linear-gradient(#cfe8ff,#6fb4ff);border-radius:0 0 14px 14px}
.plate{width:112%;margin-left:-6%;height:12px;border-radius:50%;background:linear-gradient(#fff,#c9b8f4);margin-top:-2px}
.btnrow{display:flex;gap:12px;flex-wrap:wrap;justify-content:center;margin-top:20px}
.btn{padding:13px 24px;border-radius:40px;border:1px solid rgba(213,180,255,.55);background:rgba(153,100,255,.2);color:#fff;
  font-weight:700;font-size:13px;letter-spacing:2px;cursor:pointer;font-family:inherit;transition:all .25s}
.btn:hover{background:rgba(153,100,255,.4);transform:translateY(-2px)}
.btn.gold{background:linear-gradient(135deg,var(--gold),var(--pink));color:#2a1040;border-color:transparent}
#cakeStatus{margin-top:16px;min-height:44px;color:var(--lav);font-size:15px;line-height:1.6}
#granted{font-family:'Playfair Display',serif;font-style:italic;color:var(--gold);font-size:clamp(20px,5vw,28px);
  margin-top:10px;opacity:0;transition:opacity 1s}
#granted.show{opacity:1}

/* ---------- finale ---------- */
.final-msg{color:var(--text);font-size:clamp(15px,3.8vw,18px);line-height:1.9;margin:16px 0}
.sign{font-family:'Playfair Display',serif;font-style:italic;color:var(--gold);font-size:22px;margin-top:18px}
.footer{margin-top:34px;color:#7d819e;font-size:11px;letter-spacing:3px}
</style>
</head>
<body>

<canvas id="bg"></canvas>
<canvas id="fx"></canvas>
<audio id="song" loop preload="auto" playsinline></audio>

<!-- GATE: one tap = opens the gift + starts the song (browsers need one tap to allow sound) -->
<div id="gate">
  <button class="gift" id="giftBtn" aria-label="Open your gift">🎁</button>
  <h1 id="gateTitle">A gift for you</h1>
  <p>SOMETHING SPECIAL IS INSIDE</p>
  <button class="tap" id="openBtn">TAP TO OPEN</button>
</div>

<button id="mute" aria-label="Toggle music">🔊</button>

<div id="lightbox"><img alt="Memory"></div>

<div id="scroller">

  <!-- 1. HERO -->
  <section id="hero">
    <div class="wrap">
      <div class="eyebrow rv">A SPECIAL DAY · A SPECIAL PERSON</div>
      <div class="hb rv" id="hbLine">Happy Birthday</div>
      <h1 class="big-name grad rv" id="bigName">VYASA</h1>
      <div class="sub rv" id="fullName" style="letter-spacing:4px;font-size:13px;margin-bottom:0"></div>
      <div class="date-pill rv" id="datePill"></div>
      <div class="countdown rv" id="countdown"></div>
    </div>
    <div class="scrollhint">SCROLL ↓</div>
  </section>

  <!-- 2. LIVE LIFE COUNTER -->
  <section id="life">
    <div class="wrap">
      <div class="eyebrow rv">YOUR STORY SO FAR</div>
      <h2 class="rv">You Have Been Awesome For</h2>
      <div class="sub rv" id="bornLine"></div>
      <div class="stats rv">
        <div class="card stat"><div class="n" id="sDays">0</div><div class="l">DAYS</div></div>
        <div class="card stat"><div class="n" id="sHours">0</div><div class="l">HOURS</div></div>
        <div class="card stat"><div class="n" id="sMins">0</div><div class="l">MINUTES</div></div>
        <div class="card stat"><div class="n" id="sSecs">0</div><div class="l">SECONDS</div></div>
      </div>
      <div class="sub rv" style="margin-top:22px">…and this counter is still running live. ✨</div>
    </div>
  </section>

  <!-- 3. MESSAGE -->
  <section id="message">
    <div class="wrap">
      <div class="eyebrow rv">A MESSAGE FROM THE HEART</div>
      <div class="card rv msg" id="msgCard">
        <div class="to" id="toLine"></div>
        <div id="msgBody"></div>
        <div class="hint">TAP TO SHOW ALL</div>
      </div>
    </div>
  </section>

  <!-- 4. GALLERY -->
  <section id="gallery" style="padding-left:0;padding-right:0">
    <div class="wrap" style="padding:0 20px">
      <div class="eyebrow rv">OUR BEAUTIFUL MEMORIES</div>
      <h2 class="rv">Swipe Through Our Moments</h2>
      <div class="sub rv">Every picture tells a story. Tap a photo to see it bigger.</div>
    </div>
    <div class="rail rv" id="rail"></div>
  </section>

  <!-- 5. 22 WISHES -->
  <section id="wishes">
    <div class="wrap">
      <div class="eyebrow rv">TAP EVERY NUMBER</div>
      <h2 class="rv" id="wishTitle">Wishes For You</h2>
      <div class="sub rv">Each number hides a wish. Open them all for a surprise.</div>
      <div class="orbs rv" id="orbs"></div>
      <div class="card rv"><div id="wishBox">Pick a number ✨</div></div>
      <div class="progress rv" id="progress"></div>
    </div>
  </section>

  <!-- 6. CAKE -->
  <section id="cake">
    <div class="wrap">
      <div class="eyebrow rv">MAKE A WISH</div>
      <h2 class="rv">Blow Out The Candles</h2>
      <div class="sub rv">Close your eyes, make a wish, then blow into your phone's microphone. Or tap the flames.</div>
      <div class="cake rv">
        <div class="candles" id="candles"></div>
        <div class="tier t1"></div><div class="tier t2"></div><div class="tier t3"></div>
        <div class="plate"></div>
      </div>
      <div class="btnrow rv">
        <button class="btn gold" id="blowBtn">🎤 BLOW (USE MIC)</button>
        <button class="btn" id="relightBtn">🔥 RELIGHT</button>
      </div>
      <div id="cakeStatus"></div>
      <div id="granted">Your wish has been sent. 💫</div>
    </div>
  </section>

  <!-- 7. FINALE -->
  <section id="finale">
    <div class="wrap">
      <div style="font-size:60px" class="rv">🎉 🎂 🎁</div>
      <h2 class="rv grad" id="finalTitle" style="font-size:clamp(28px,7vw,54px);margin-top:12px"></h2>
      <div class="card rv" style="margin-top:20px">
        <p class="final-msg" id="finalMsg"></p>
        <div class="sign" id="sign"></div>
      </div>
      <div class="btnrow rv" style="margin-top:26px">
        <button class="btn gold" id="againBtn">🎊 CELEBRATE AGAIN</button>
        <button class="btn" id="topBtn">↑ BACK TO TOP</button>
      </div>
      <div class="footer rv" id="footer"></div>
    </div>
  </section>
</div>

<script>
const CFG = __CFG__;
const PHOTOS = __PHOTOS__;
const SONG = __SONG__;

const $ = id => document.getElementById(id);
const pad = n => String(n).padStart(2, '0');
const ordinal = n => { const s=['th','st','nd','rd'], v=n%100; return n+(s[(v-20)%10]||s[v]||s[0]); };

/* ---------- date maths ---------- */
const dob = new Date(CFG.dob[0], CFG.dob[1]-1, CFG.dob[2], 0, 0, 0);
const now0 = new Date();
let bYear = now0.getFullYear();
const bdayThis = new Date(bYear, CFG.birthday_month-1, CFG.birthday_day, 0,0,0);
const bdayEnd  = new Date(bYear, CFG.birthday_month-1, CFG.birthday_day+1, 0,0,0);
if (now0 >= bdayEnd) bYear += 1;                         // birthday already passed -> next one
const bday = new Date(bYear, CFG.birthday_month-1, CFG.birthday_day, 0,0,0);
const turning = bYear - CFG.dob[0];                      // 2026 - 2004 = 22
const months = ['JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY','AUGUST','SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER'];
const weekday = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'][dob.getDay()];

/* ---------- fill text ---------- */
document.title = 'Happy Birthday ' + CFG.first_name;
$('gateTitle').textContent = 'A gift for ' + CFG.first_name;
$('bigName').textContent = CFG.first_name.toUpperCase();
$('fullName').textContent = CFG.full_name.toUpperCase();
$('hbLine').textContent = 'Happy ' + ordinal(turning) + ' Birthday';
$('datePill').textContent = pad(CFG.birthday_day) + ' · ' + months[CFG.birthday_month-1] + ' · ' + bYear;
$('bornLine').textContent = 'Born on a ' + weekday + ', ' + CFG.dob[2] + ' ' + months[CFG.dob[1]-1].charAt(0) + months[CFG.dob[1]-1].slice(1).toLowerCase() + ' ' + CFG.dob[0];
$('toLine').textContent = 'To my wonderful brother ' + CFG.first_name + ' 💜';
$('wishTitle').textContent = turning + ' Wishes For ' + turning;
$('finalTitle').textContent = 'HAPPY ' + turning + (turning%10===1&&turning!==11?'ST':turning%10===2&&turning!==12?'ND':turning%10===3&&turning!==13?'RD':'TH') + ' BIRTHDAY, ' + CFG.first_name.toUpperCase() + '!';
$('finalMsg').innerHTML = 'Another year, another chapter, another beautiful beginning. ' +
  'May this year bring you closer to every dream you have ever imagined.<br><br>' +
  'No matter how old we get, you will always be my brother, my friend and someone I will always stand beside.';
$('sign').textContent = '— With love, ' + CFG.from_name + ' ❤️';
$('footer').textContent = 'MADE WITH ❤️ FOR ' + CFG.full_name.toUpperCase() + ' · ' + pad(CFG.birthday_day) + ' ' + months[CFG.birthday_month-1] + ' ' + bYear;

/* ---------- live counters ---------- */
function tick(){
  const now = new Date();
  const diff = now - dob;
  $('sDays').textContent  = Math.floor(diff/864e5).toLocaleString('en-IN');
  $('sHours').textContent = Math.floor(diff/36e5).toLocaleString('en-IN');
  $('sMins').textContent  = Math.floor(diff/6e4).toLocaleString('en-IN');
  $('sSecs').textContent  = Math.floor(diff/1e3).toLocaleString('en-IN');

  const cd = $('countdown');
  if (now < bday){
    const d = bday - now;
    const h = Math.floor(d/36e5), m = Math.floor(d%36e5/6e4), s = Math.floor(d%6e4/1e3);
    cd.innerHTML = 'Your day begins in <b>' + pad(h) + ':' + pad(m) + ':' + pad(s) + '</b>';
  } else {
    cd.innerHTML = '<b>🎉 TODAY IS YOUR DAY 🎉</b>';
  }
}
tick(); setInterval(tick, 1000);

/* ---------- starfield ---------- */
const bg = $('bg'), bc = bg.getContext('2d');
let stars = [];
function sizeCanvas(c){ c.width = innerWidth; c.height = innerHeight; }
function makeStars(){
  sizeCanvas(bg);
  const n = Math.min(140, Math.floor(innerWidth*innerHeight/9000));
  stars = Array.from({length:n}, () => ({x:Math.random()*bg.width,y:Math.random()*bg.height,r:Math.random()*1.5+.3,p:Math.random()*6.28,s:Math.random()*.02+.005}));
}
function drawStars(){
  bc.clearRect(0,0,bg.width,bg.height);
  for (const s of stars){ s.p += s.s; bc.globalAlpha = .35 + .65*Math.abs(Math.sin(s.p)); bc.fillStyle='#fff'; bc.beginPath(); bc.arc(s.x,s.y,s.r,0,6.28); bc.fill(); }
  requestAnimationFrame(drawStars);
}
makeStars(); drawStars();

/* ---------- confetti + fireworks ---------- */
const fx = $('fx'), fc = fx.getContext('2d');
let parts = [], running = false;
const COLORS = ['#f4d58d','#ff9ad5','#d5b4ff','#7cc8ff','#ffffff','#ff7a7a','#8dffb0'];
function sizeFx(){ sizeCanvas(fx); }
sizeFx();
addEventListener('resize', () => { sizeFx(); makeStars(); });

function confetti(n = 150){
  for (let i=0;i<n;i++){
    const left = i%2===0;
    parts.push({t:'c',x:left?0:fx.width,y:fx.height*.75,vx:(left?1:-1)*(Math.random()*9+3),vy:-(Math.random()*15+7),
      g:.28,w:Math.random()*8+4,h:Math.random()*5+3,rot:Math.random()*6,vr:(Math.random()-.5)*.4,
      c:COLORS[(Math.random()*COLORS.length)|0],life:200});
  }
  go();
}
function firework(x, y){
  x = x ?? Math.random()*fx.width; y = y ?? Math.random()*fx.height*.5 + 40;
  const col = COLORS[(Math.random()*COLORS.length)|0];
  for (let i=0;i<60;i++){
    const a = Math.random()*6.28, sp = Math.random()*5+1.5;
    parts.push({t:'f',x,y,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,g:.05,r:Math.random()*2+1,c:col,life:70});
  }
  go();
}
function showtime(){ confetti(160); for (let i=0;i<6;i++) setTimeout(()=>firework(), i*350); }
function go(){ if (!running){ running = true; requestAnimationFrame(loopFx); } }
function loopFx(){
  fc.clearRect(0,0,fx.width,fx.height);
  parts = parts.filter(p => p.life > 0 && p.y < fx.height + 40);
  for (const p of parts){
    p.life--; p.vy += p.g; p.x += p.vx; p.y += p.vy;
    if (p.t==='c'){ p.vx *= .99; p.rot += p.vr; fc.save(); fc.translate(p.x,p.y); fc.rotate(p.rot); fc.fillStyle=p.c; fc.fillRect(-p.w/2,-p.h/2,p.w,p.h); fc.restore(); }
    else { p.vx *= .985; fc.globalAlpha = Math.max(p.life/70,0); fc.fillStyle=p.c; fc.beginPath(); fc.arc(p.x,p.y,p.r,0,6.28); fc.fill(); fc.globalAlpha=1; }
  }
  if (parts.length) requestAnimationFrame(loopFx); else { running = false; fc.clearRect(0,0,fx.width,fx.height); }
}
addEventListener('pointerdown', e => { if (e.target.closest('#gate')) return; firework(e.clientX, e.clientY); }, {passive:true});

/* ---------- music + gate ---------- */
const song = $('song'), muteBtn = $('mute');
let musicOn = false;
if (SONG) song.src = SONG;
song.volume = .85;

function playSong(){
  if (!SONG) return Promise.resolve();
  return song.play().then(() => { musicOn = true; muteBtn.textContent = '🔊'; }).catch(() => { musicOn = false; muteBtn.textContent = '🔇'; });
}
playSong();                                   // works if the browser already allows autoplay

function openGift(){
  $('gate').classList.add('gone');
  muteBtn.classList.add('show');
  playSong();                                 // the tap itself unlocks sound on every browser
  showtime();
}
$('giftBtn').addEventListener('click', openGift);
$('openBtn').addEventListener('click', openGift);
muteBtn.addEventListener('click', () => {
  if (song.paused){ playSong(); } else { song.pause(); musicOn = false; muteBtn.textContent = '🔇'; }
});
document.addEventListener('visibilitychange', () => { if (document.hidden) song.pause(); else if (musicOn) song.play().catch(()=>{}); });

/* ---------- scroll reveal ---------- */
const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting){
    e.target.classList.add('in');
    if (e.target.id === 'msgCard') startTyping();
  }
}), {root: $('scroller'), threshold: .18});
document.querySelectorAll('.rv').forEach(el => io.observe(el));

/* ---------- typewriter message ---------- */
const body = $('msgBody');
CFG.message.forEach(() => body.appendChild(document.createElement('p')));
let typingStarted = false, typingDone = false, skip = false;
async function startTyping(){
  if (typingStarted) return; typingStarted = true;
  const ps = body.querySelectorAll('p');
  for (let i=0;i<ps.length;i++){
    ps[i].classList.add('caret');
    const txt = CFG.message[i];
    for (let k=0;k<txt.length;k++){
      if (skip){ ps[i].textContent = txt; break; }
      ps[i].textContent = txt.slice(0,k+1);
      await new Promise(r => setTimeout(r, 22));
    }
    ps[i].textContent = txt; ps[i].classList.remove('caret');
  }
  typingDone = true;
}
$('msgCard').addEventListener('click', () => { skip = true; if (!typingStarted) startTyping(); });

/* ---------- gallery ---------- */
const rail = $('rail');
const count = PHOTOS.length || 5;
for (let i=0;i<count;i++){
  const f = document.createElement('figure'); f.className = 'polaroid';
  if (PHOTOS[i]){ const img = document.createElement('img'); img.src = PHOTOS[i]; img.alt = 'Memory ' + (i+1); img.loading = 'lazy'; f.appendChild(img);
    f.addEventListener('click', () => { const lb = $('lightbox'); lb.querySelector('img').src = PHOTOS[i]; lb.classList.add('show'); }); }
  else { const ph = document.createElement('div'); ph.className = 'ph'; ph.textContent = 'Add photo' + (i+1) + '.jpeg to the assets folder 📸'; f.appendChild(ph); }
  const cap = document.createElement('figcaption'); cap.textContent = CFG.captions[i % CFG.captions.length]; f.appendChild(cap);
  rail.appendChild(f);
}
$('lightbox').addEventListener('click', () => $('lightbox').classList.remove('show'));

/* ---------- wishes ---------- */
const orbs = $('orbs'); let opened = new Set();
const total = CFG.wishes.length;
function updProgress(){ $('progress').textContent = opened.size + ' / ' + total + ' WISHES OPENED'; }
CFG.wishes.forEach((w, i) => {
  const b = document.createElement('button'); b.className = 'orb'; b.textContent = i+1; b.setAttribute('aria-label','Wish ' + (i+1));
  b.addEventListener('click', () => {
    const box = $('wishBox'); box.textContent = w; box.classList.remove('pop'); void box.offsetWidth; box.classList.add('pop');
    b.classList.add('open'); opened.add(i); updProgress();
    if (opened.size === total){ setTimeout(showtime, 600); }
  });
  orbs.appendChild(b);
});
updProgress();

/* ---------- cake ---------- */
const candlesEl = $('candles');
const candleCount = turning;
for (let i=0;i<candleCount;i++){
  const c = document.createElement('div'); c.className = 'candle'; c.innerHTML = '<div class="flame"></div>';
  c.addEventListener('click', () => { c.classList.add('out'); checkAllOut(); });
  candlesEl.appendChild(c);
}
$('cakeStatus').textContent = candleCount + ' candles are lit. Make a wish! 🕯️';
let micStream = null, micCtx = null, micRaf = null;

function checkAllOut(){
  const left = candlesEl.querySelectorAll('.candle:not(.out)').length;
  if (left === 0){
    stopMic();
    $('cakeStatus').textContent = 'All candles out. Wish accepted! 🎉';
    $('granted').classList.add('show');
    showtime();
  } else {
    $('cakeStatus').textContent = left + ' candle' + (left>1?'s':'') + ' still burning…';
  }
}
function extinguishAll(){
  const cs = [...candlesEl.querySelectorAll('.candle:not(.out)')];
  cs.forEach((c,i) => setTimeout(() => { c.classList.add('out'); if (i===cs.length-1) checkAllOut(); }, i*70));
}
function stopMic(){
  if (micRaf) cancelAnimationFrame(micRaf); micRaf = null;
  if (micStream){ micStream.getTracks().forEach(t => t.stop()); micStream = null; }
  if (micCtx){ micCtx.close().catch(()=>{}); micCtx = null; }
  if (musicOn) song.volume = .85;
}
$('blowBtn').addEventListener('click', async () => {
  stopMic();
  try{
    micStream = await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:false}});
    micCtx = new (window.AudioContext || window.webkitAudioContext)();
    const src = micCtx.createMediaStreamSource(micStream);
    const an = micCtx.createAnalyser(); an.fftSize = 512; src.connect(an);
    const data = new Uint8Array(an.fftSize); let hot = 0;
    song.volume = .12;                         // lower the song so it does not trigger the mic
    $('cakeStatus').textContent = '🎤 Listening… take a deep breath and BLOW!';
    const loop = () => {
      an.getByteTimeDomainData(data);
      let s = 0; for (const v of data){ const d = (v-128)/128; s += d*d; }
      const rms = Math.sqrt(s/data.length);
      hot = rms > .22 ? hot+1 : 0;
      if (hot > 7){ stopMic(); extinguishAll(); return; }
      micRaf = requestAnimationFrame(loop);
    };
    loop();
  } catch(e){
    $('cakeStatus').textContent = 'Microphone is not available here, so just tap the flames to blow them out 👆';
  }
});
$('relightBtn').addEventListener('click', () => {
  stopMic();
  candlesEl.querySelectorAll('.candle').forEach(c => c.classList.remove('out'));
  $('granted').classList.remove('show');
  $('cakeStatus').textContent = candleCount + ' candles are lit. Make a wish! 🕯️';
});

/* ---------- finale buttons ---------- */
$('againBtn').addEventListener('click', showtime);
$('topBtn').addEventListener('click', () => $('scroller').scrollTo({top:0,behavior:'smooth'}));
</script>
</body>
</html>
"""

html = (
    HTML.replace("__CFG__", js_json(CONFIG))
    .replace("__PHOTOS__", js_json(load_photos()))
    .replace("__SONG__", js_json(load_music()))
)

components.html(html, height=800, scrolling=True)
