"""
Happy Birthday, Vyasa  -  v2  (interactive birthday experience)
----------------------------------------------------------------
Folder layout:

    your_project/
    ├── app.py                  (this file)
    ├── requirements.txt        (streamlit + pillow)
    └── assets/
        ├── photo1.jpeg ... photo5.jpeg   (any number of photo*.jpg / .jpeg / .png / .webp)
        └── birthday_music.mp3            (keep under ~5 MB)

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

    # "Open when..." letters. Change the text to your own words.
    "letters": [
        {
            "title": "Open when you feel low",
            "text": "Hard days do not last, but brothers do. Whatever is weighing on you today, "
                    "remember that you have handled every bad day so far. Call me. I will listen.",
        },
        {
            "title": "Open when you doubt yourself",
            "text": "You are more capable than you think. Every big thing looked impossible before "
                    "someone did it. Take one small step today, and I will be cheering for you.",
        },
        {
            "title": "Open when you achieve something big",
            "text": "I knew you could do it! Celebrate properly, and tell me first. "
                    "Whatever you reach, I will always be your proudest fan.",
        },
    ],

    # Scratch card reward. Write a real treat or promise you can keep!
    "scratch_title": "A GIFT FROM YOUR BROTHER",
    "scratch_text": "One treat of your choice, on me! 🍕🎁",

    # Balloon game: how many points to win (golden balloons give 3)
    "game_target": 22,

    "secret_message": "🤫 Secret found! Whenever you need me, I am just one call away.",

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
            img.thumbnail((1100, 1100))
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
#fx{z-index:60}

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
.btnrow{display:flex;gap:12px;flex-wrap:wrap;justify-content:center;margin-top:20px}
.btn{padding:13px 24px;border-radius:40px;border:1px solid rgba(213,180,255,.55);background:rgba(153,100,255,.2);color:#fff;
  font-weight:700;font-size:13px;letter-spacing:2px;cursor:pointer;font-family:inherit;transition:all .25s}
.btn:hover{background:rgba(153,100,255,.4);transform:translateY(-2px)}
.btn.gold{background:linear-gradient(135deg,var(--gold),var(--pink));color:#2a1040;border-color:transparent}

/* ---------- gate + intro ---------- */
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
#intro{position:fixed;inset:0;z-index:98;display:none;align-items:center;justify-content:center;background:#050713;
  font-family:'Cinzel',serif;font-weight:800;text-align:center;padding:20px;transition:opacity .9s}
#intro.show{display:flex}
#intro.fade{opacity:0}
#introText{font-size:clamp(70px,28vw,200px);background:linear-gradient(90deg,var(--gold),var(--pink),var(--sky));
  -webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;animation:zoom .8s ease-out}
#introText.small{font-size:clamp(28px,9vw,64px);letter-spacing:4px}
@keyframes zoom{from{transform:scale(2.2);opacity:0}to{transform:scale(1);opacity:1}}

#mute{position:fixed;top:max(14px,env(safe-area-inset-top));right:14px;z-index:90;width:46px;height:46px;border-radius:50%;
  border:1px solid rgba(213,180,255,.5);background:rgba(20,15,50,.7);color:#fff;font-size:20px;cursor:pointer;
  display:none;align-items:center;justify-content:center;backdrop-filter:blur(8px)}
#mute.show{display:flex}
#dots{position:fixed;right:9px;top:50%;transform:translateY(-50%);z-index:80;display:none;flex-direction:column;gap:11px}
#dots.show{display:flex}
.dot{width:8px;height:8px;border-radius:50%;background:rgba(255,255,255,.3);border:0;cursor:pointer;transition:all .3s;padding:0}
.dot.on{background:var(--gold);transform:scale(1.7);box-shadow:0 0 10px var(--gold)}
#toast{position:fixed;left:50%;bottom:max(26px,env(safe-area-inset-bottom));transform:translate(-50%,40px);z-index:99;
  background:rgba(30,20,70,.92);border:1px solid rgba(244,213,141,.6);color:var(--gold);padding:14px 22px;border-radius:18px;
  max-width:88vw;text-align:center;font-size:15px;line-height:1.5;opacity:0;transition:all .5s;pointer-events:none}
#toast.show{opacity:1;transform:translate(-50%,0)}
#sky{position:fixed;inset:0;z-index:55;pointer-events:none;overflow:hidden}

/* ---------- hero + visualizer ---------- */
.stage{position:relative;width:100%;display:flex;flex-direction:column;align-items:center;padding:30px 0}
#viz{position:absolute;left:50%;top:50%;width:min(92vw,560px);height:min(92vw,560px);transform:translate(-50%,-50%);
  position:absolute;z-index:0;pointer-events:none}
.stage>*:not(#viz){position:relative;z-index:1}
.big-name{font-family:'Cinzel',serif;font-weight:800;line-height:1.15;letter-spacing:3px;font-size:clamp(40px,11vw,96px);
  margin:6px 0;cursor:pointer;user-select:none;transition:transform .08s}
.hb{font-family:'Playfair Display',serif;font-style:italic;color:var(--gold);font-size:clamp(20px,5vw,30px)}
.date-pill{display:inline-block;margin:22px 0;padding:10px 22px;color:var(--gold);letter-spacing:5px;font-size:13px;
  border-top:1px solid rgba(244,213,141,.45);border-bottom:1px solid rgba(244,213,141,.45)}
.countdown{margin-top:6px;color:var(--lav);font-size:14px;letter-spacing:2px;min-height:22px}
.countdown b{color:#fff;font-family:'Cinzel',serif;font-size:20px;letter-spacing:3px}
.scrollhint{position:absolute;bottom:max(22px,env(safe-area-inset-bottom));left:50%;transform:translateX(-50%);
  color:var(--muted);font-size:11px;letter-spacing:4px;animation:nudge 2s infinite}
@keyframes nudge{0%,100%{transform:translate(-50%,0)}50%{transform:translate(-50%,8px)}}

/* ---------- live counter ---------- */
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

/* ---------- open-when letters ---------- */
.letters{display:flex;flex-direction:column;gap:14px;text-align:left}
.letter{cursor:pointer;padding:0;overflow:hidden;transition:all .4s}
.letter .head{display:flex;align-items:center;gap:14px;padding:18px 22px}
.letter .env{font-size:30px;transition:transform .5s}
.letter .ttl{font-family:'Playfair Display',serif;font-style:italic;font-size:clamp(17px,4.4vw,21px);color:var(--gold);flex:1}
.letter .arrow{color:var(--muted);transition:transform .4s}
.letter .body{max-height:0;overflow:hidden;padding:0 22px;color:var(--text);line-height:1.9;font-size:clamp(15px,3.8vw,17px);
  transition:max-height .6s ease,padding .6s ease}
.letter.open .body{max-height:420px;padding:0 22px 22px}
.letter.open .env{transform:rotate(-12deg) scale(1.15)}
.letter.open .arrow{transform:rotate(180deg)}

/* ---------- balloon game ---------- */
#arena{position:relative;width:100%;height:min(56vh,440px);border-radius:24px;overflow:hidden;
  border:1px solid rgba(200,180,255,.25);background:linear-gradient(#0e1440,#1a1250 70%,#2a1560);touch-action:manipulation}
#arenaMsg{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;flex-direction:column;
  color:var(--muted);letter-spacing:2px;font-size:14px;padding:20px;z-index:2;text-align:center;pointer-events:none;line-height:1.8}
.balloon{position:absolute;bottom:-90px;width:48px;height:60px;border-radius:50% 50% 48% 48%;background:var(--c);cursor:pointer;
  box-shadow:inset -8px -8px 14px rgba(0,0,0,.22),inset 6px 6px 10px rgba(255,255,255,.3);
  animation:rise var(--d) linear forwards;z-index:1}
.balloon::after{content:"";position:absolute;left:50%;top:100%;width:1px;height:26px;background:rgba(255,255,255,.5)}
.balloon.gold{box-shadow:0 0 18px 4px rgba(244,213,141,.7),inset -8px -8px 14px rgba(0,0,0,.2)}
@keyframes rise{from{transform:translateY(0)}to{transform:translateY(calc(-1 * var(--h)))}}
.score{font-family:'Cinzel',serif;font-size:22px;color:var(--gold);margin-bottom:14px;letter-spacing:3px}

/* ---------- scratch card ---------- */
.scratchbox{position:relative;width:min(88vw,360px);height:210px;margin:0 auto;border-radius:20px;overflow:hidden;
  box-shadow:0 20px 50px rgba(0,0,0,.45);border:1px solid rgba(244,213,141,.5)}
.reward{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;
  background:linear-gradient(135deg,#2a1560,#5a2a9a);padding:18px}
.reward .rt{font-size:11px;letter-spacing:4px;color:var(--lav)}
.reward .rx{font-family:'Playfair Display',serif;font-style:italic;font-size:clamp(19px,5vw,25px);color:var(--gold);line-height:1.5}
#scratch{position:absolute;inset:0;width:100%;height:100%;pointer-events:auto;touch-action:none;cursor:crosshair;transition:opacity .8s}
#scratch.done{opacity:0;pointer-events:none}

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

/* ---------- sky lantern ---------- */
.lantern-form{display:flex;gap:10px;max-width:520px;margin:0 auto;flex-wrap:wrap;justify-content:center}
.lantern-form input{flex:1 1 220px;padding:14px 18px;border-radius:40px;border:1px solid rgba(213,180,255,.5);
  background:rgba(255,255,255,.08);color:#fff;font-size:15px;font-family:inherit;outline:none}
.lantern-form input::placeholder{color:#9a9fc0}
.lantern{position:absolute;bottom:-160px;width:70px;animation:lift var(--d) ease-in forwards}
.lbody{width:70px;height:84px;border-radius:40% 40% 30% 30%/50% 50% 30% 30%;
  background:radial-gradient(circle at 50% 70%,#fff3b0,#ffb347 60%,#ff7a18);box-shadow:0 0 35px 12px rgba(255,170,60,.55);
  animation:sway 3s ease-in-out infinite}
.ltext{margin-top:8px;font-size:12px;color:#ffe9b8;text-align:center;width:160px;margin-left:-45px;line-height:1.3;
  text-shadow:0 0 6px #000;font-family:'Playfair Display',serif;font-style:italic}
@keyframes lift{from{transform:translateY(0);opacity:1}85%{opacity:1}to{transform:translateY(calc(-1 * (100vh + 260px)));opacity:0}}
@keyframes sway{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg)}}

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
<div id="sky"></div>
<audio id="song" loop preload="auto" playsinline></audio>

<div id="gate">
  <button class="gift" id="giftBtn" aria-label="Open your gift">🎁</button>
  <h1 id="gateTitle">A gift for you</h1>
  <p>SOMETHING SPECIAL IS INSIDE</p>
  <button class="tap" id="openBtn">TAP TO OPEN</button>
</div>
<div id="intro"><div id="introText"></div></div>

<button id="mute" aria-label="Toggle music">🔊</button>
<div id="dots"></div>
<div id="toast"></div>
<div id="lightbox"><img alt="Memory"></div>

<div id="scroller">

  <!-- 1. HERO with music-reactive ring -->
  <section id="hero" data-title="Home">
    <div class="stage">
      <canvas id="viz"></canvas>
      <div class="eyebrow rv">A SPECIAL DAY · A SPECIAL PERSON</div>
      <div class="hb rv" id="hbLine">Happy Birthday</div>
      <h1 class="big-name grad rv" id="bigName">VYASA</h1>
      <div class="sub rv" id="fullName" style="letter-spacing:4px;font-size:13px;margin-bottom:0"></div>
      <div class="date-pill rv" id="datePill"></div>
      <div class="countdown rv" id="countdown"></div>
    </div>
    <div class="scrollhint">SCROLL ↓</div>
  </section>

  <!-- 2. LIVE COUNTER -->
  <section id="life" data-title="Your story">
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
  <section id="message" data-title="Message">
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
  <section id="gallery" data-title="Memories" style="padding-left:0;padding-right:0">
    <div class="wrap" style="padding:0 20px">
      <div class="eyebrow rv">OUR BEAUTIFUL MEMORIES</div>
      <h2 class="rv">Swipe Through Our Moments</h2>
      <div class="sub rv">Every picture tells a story. Tap a photo to see it bigger.</div>
    </div>
    <div class="rail rv" id="rail"></div>
  </section>

  <!-- 5. OPEN WHEN LETTERS -->
  <section id="letters" data-title="Letters">
    <div class="wrap">
      <div class="eyebrow rv">SEALED FOR LATER</div>
      <h2 class="rv">Open When…</h2>
      <div class="sub rv">Little letters for the moments life needs them. Tap one to open.</div>
      <div class="letters rv" id="lettersList"></div>
    </div>
  </section>

  <!-- 6. BALLOON GAME -->
  <section id="game" data-title="Game">
    <div class="wrap">
      <div class="eyebrow rv">BIRTHDAY MINI GAME</div>
      <h2 class="rv">Pop The Balloons</h2>
      <div class="sub rv">Pop balloons to score. Golden ones are worth 3!</div>
      <div class="score rv" id="score"></div>
      <div id="arena" class="rv">
        <div id="arenaMsg">TAP START,<br>THEN POP AS MANY AS YOU CAN 🎈</div>
      </div>
      <div class="btnrow rv"><button class="btn gold" id="startBtn">▶ START GAME</button></div>
    </div>
  </section>

  <!-- 7. SCRATCH CARD -->
  <section id="gift" data-title="Gift">
    <div class="wrap">
      <div class="eyebrow rv" id="scratchTitle"></div>
      <h2 class="rv">Scratch To Reveal</h2>
      <div class="sub rv">Use your finger (or mouse) and scratch the silver card.</div>
      <div class="scratchbox rv">
        <div class="reward"><div class="rt" id="rewardTitle"></div><div class="rx" id="rewardText"></div></div>
        <canvas id="scratch"></canvas>
      </div>
    </div>
  </section>

  <!-- 8. 22 WISHES -->
  <section id="wishes" data-title="Wishes">
    <div class="wrap">
      <div class="eyebrow rv">TAP EVERY NUMBER</div>
      <h2 class="rv" id="wishTitle">Wishes For You</h2>
      <div class="sub rv">Each number hides a wish. Open them all for a surprise.</div>
      <div class="orbs rv" id="orbs"></div>
      <div class="card rv"><div id="wishBox">Pick a number ✨</div></div>
      <div class="progress rv" id="progress"></div>
    </div>
  </section>

  <!-- 9. SKY LANTERN -->
  <section id="lantern" data-title="Lantern">
    <div class="wrap">
      <div class="eyebrow rv">YOUR TURN</div>
      <h2 class="rv">Release A Wish Lantern</h2>
      <div class="sub rv">Write your own wish for this new year and send it floating into the sky. 🏮</div>
      <div class="lantern-form rv">
        <input id="lanternInput" maxlength="60" placeholder="Type your wish here…" autocomplete="off">
        <button class="btn gold" id="lanternBtn">RELEASE 🏮</button>
      </div>
    </div>
  </section>

  <!-- 10. CAKE -->
  <section id="cake" data-title="Cake">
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

  <!-- 11. FINALE -->
  <section id="finale" data-title="Finale">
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
const COLORS = ['#f4d58d','#ff9ad5','#d5b4ff','#7cc8ff','#ffffff','#ff7a7a','#8dffb0'];
const scroller = $('scroller');

function toast(msg, ms = 3800){
  const t = $('toast'); t.textContent = msg; t.classList.add('show');
  clearTimeout(toast._t); toast._t = setTimeout(() => t.classList.remove('show'), ms);
}

/* ---------- date maths ---------- */
const dob = new Date(CFG.dob[0], CFG.dob[1]-1, CFG.dob[2], 0, 0, 0);
const now0 = new Date();
let bYear = now0.getFullYear();
const bdayEnd = new Date(bYear, CFG.birthday_month-1, CFG.birthday_day+1, 0,0,0);
if (now0 >= bdayEnd) bYear += 1;
const bday = new Date(bYear, CFG.birthday_month-1, CFG.birthday_day, 0,0,0);
const turning = bYear - CFG.dob[0];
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
$('scratchTitle').textContent = CFG.scratch_title;
$('rewardTitle').textContent = CFG.scratch_title;
$('rewardText').textContent = CFG.scratch_text;
$('finalTitle').textContent = 'HAPPY ' + ordinal(turning).toUpperCase() + ' BIRTHDAY, ' + CFG.first_name.toUpperCase() + '!';
$('finalMsg').innerHTML = 'Another year, another chapter, another beautiful beginning. ' +
  'May this year bring you closer to every dream you have ever imagined.<br><br>' +
  'No matter how old we get, you will always be my brother, my friend and someone I will always stand beside.';
$('sign').textContent = '— With love, ' + CFG.from_name + ' ❤️';
$('footer').textContent = 'MADE WITH ❤️ FOR ' + CFG.full_name.toUpperCase() + ' · ' + pad(CFG.birthday_day) + ' ' + months[CFG.birthday_month-1] + ' ' + bYear;

/* ---------- live counters ---------- */
function tick(){
  const now = new Date(), diff = now - dob;
  $('sDays').textContent  = Math.floor(diff/864e5).toLocaleString('en-IN');
  $('sHours').textContent = Math.floor(diff/36e5).toLocaleString('en-IN');
  $('sMins').textContent  = Math.floor(diff/6e4).toLocaleString('en-IN');
  $('sSecs').textContent  = Math.floor(diff/1e3).toLocaleString('en-IN');
  const cd = $('countdown');
  if (now < bday){
    const d = bday - now;
    cd.innerHTML = 'Your day begins in <b>' + pad(Math.floor(d/36e5)) + ':' + pad(Math.floor(d%36e5/6e4)) + ':' + pad(Math.floor(d%6e4/1e3)) + '</b>';
  } else cd.innerHTML = '<b>🎉 TODAY IS YOUR DAY 🎉</b>';
}
tick(); setInterval(tick, 1000);

/* ---------- starfield with depth parallax (scroll + tilt/mouse) ---------- */
const bg = $('bg'), bc = bg.getContext('2d');
let stars = [], tiltX = 0, tiltY = 0;
function sizeCanvas(c){ c.width = innerWidth; c.height = innerHeight; }
function makeStars(){
  sizeCanvas(bg);
  const n = Math.min(150, Math.floor(innerWidth*innerHeight/9000));
  stars = Array.from({length:n}, () => { const z = Math.random();
    return {x:Math.random()*bg.width,y:Math.random()*bg.height,z,r:z*1.6+.3,p:Math.random()*6.28,s:Math.random()*.02+.005}; });
}
function drawStars(){
  bc.clearRect(0,0,bg.width,bg.height);
  const sy = scroller.scrollTop;
  for (const s of stars){
    s.p += s.s;
    const x = ((s.x + tiltX*s.z*40) % bg.width + bg.width) % bg.width;
    const y = (((s.y - sy*s.z*.25 + tiltY*s.z*40) % bg.height) + bg.height) % bg.height;
    bc.globalAlpha = .35 + .65*Math.abs(Math.sin(s.p)); bc.fillStyle = '#fff';
    bc.beginPath(); bc.arc(x,y,s.r,0,6.28); bc.fill();
  }
  requestAnimationFrame(drawStars);
}
addEventListener('pointermove', e => { if (e.pointerType==='mouse'){ tiltX = (e.clientX/innerWidth-.5)*2; tiltY = (e.clientY/innerHeight-.5)*2; } }, {passive:true});
addEventListener('deviceorientation', e => { if (e.gamma!=null){ tiltX = Math.max(-1,Math.min(1,e.gamma/30)); tiltY = Math.max(-1,Math.min(1,(e.beta-45)/30)); } }, {passive:true});
makeStars(); drawStars();

/* ---------- confetti + fireworks + sparkle trail ---------- */
const fx = $('fx'), fc = fx.getContext('2d');
let parts = [], running = false;
function sizeFx(){ sizeCanvas(fx); }
sizeFx();
addEventListener('resize', () => { sizeFx(); makeStars(); sizeViz(); });

function confetti(n = 150){
  for (let i=0;i<n;i++){
    const left = i%2===0;
    parts.push({t:'c',x:left?0:fx.width,y:fx.height*.75,vx:(left?1:-1)*(Math.random()*9+3),vy:-(Math.random()*15+7),
      g:.28,w:Math.random()*8+4,h:Math.random()*5+3,rot:Math.random()*6,vr:(Math.random()-.5)*.4,
      c:COLORS[(Math.random()*COLORS.length)|0],life:200});
  }
  go();
}
function burst(x, y, col, n = 60, life = 70){
  col = col || COLORS[(Math.random()*COLORS.length)|0];
  for (let i=0;i<n;i++){
    const a = Math.random()*6.28, sp = Math.random()*5+1.5;
    parts.push({t:'f',x,y,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,g:.05,r:Math.random()*2+1,c:col,life,max:life});
  }
  go();
}
function firework(x, y){ burst(x ?? Math.random()*fx.width, y ?? Math.random()*fx.height*.5 + 40); }
function sparkle(x, y){
  parts.push({t:'f',x,y,vx:(Math.random()-.5)*1.5,vy:(Math.random()-.5)*1.5,g:.03,r:Math.random()*2+.8,
    c:COLORS[(Math.random()*COLORS.length)|0],life:30,max:30}); go();
}
function showtime(){ confetti(160); for (let i=0;i<6;i++) setTimeout(()=>firework(), i*350); }
function go(){ if (!running){ running = true; requestAnimationFrame(loopFx); } }
function loopFx(){
  fc.clearRect(0,0,fx.width,fx.height);
  parts = parts.filter(p => p.life > 0 && p.y < fx.height + 40);
  for (const p of parts){
    p.life--; p.vy += p.g; p.x += p.vx; p.y += p.vy;
    if (p.t==='c'){ p.vx *= .99; p.rot += p.vr; fc.save(); fc.translate(p.x,p.y); fc.rotate(p.rot); fc.fillStyle=p.c; fc.fillRect(-p.w/2,-p.h/2,p.w,p.h); fc.restore(); }
    else { p.vx *= .985; fc.globalAlpha = Math.max(p.life/p.max,0); fc.fillStyle=p.c; fc.beginPath(); fc.arc(p.x,p.y,p.r,0,6.28); fc.fill(); fc.globalAlpha=1; }
  }
  if (parts.length) requestAnimationFrame(loopFx); else { running = false; fc.clearRect(0,0,fx.width,fx.height); }
}
let lastSp = 0;
addEventListener('pointermove', e => { if (e.pointerType==='mouse' && Date.now()-lastSp > 28){ lastSp = Date.now(); sparkle(e.clientX,e.clientY); } }, {passive:true});
addEventListener('pointerdown', e => { if (e.target.closest('#gate,.balloon,#scratch,input,button,.letter,.orb,.candle')) return; firework(e.clientX, e.clientY); }, {passive:true});

/* ---------- music visualizer ring (reacts to the song) ---------- */
const viz = $('viz'), vc = viz.getContext('2d');
let actx = null, analyser = null, freq = null, bassPulse = 0;
function sizeViz(){ const r = viz.getBoundingClientRect(); viz.width = r.width||400; viz.height = r.height||400; }
sizeViz();
function connectAnalyser(){
  if (!SONG || actx) return;
  try{
    actx = new (window.AudioContext || window.webkitAudioContext)();
    const src = actx.createMediaElementSource(song);
    analyser = actx.createAnalyser(); analyser.fftSize = 256; analyser.smoothingTimeConstant = .8;
    src.connect(analyser); analyser.connect(actx.destination);
    freq = new Uint8Array(analyser.frequencyBinCount);
    actx.resume();
  } catch(e){ actx = null; analyser = null; }
}
function drawViz(t){
  const w = viz.width, h = viz.height, cx = w/2, cy = h/2, N = 72;
  vc.clearRect(0,0,w,h);
  let bass = 0;
  if (analyser && !song.paused){ analyser.getByteFrequencyData(freq); for (let i=0;i<6;i++) bass += freq[i]; bass /= 6*255; }
  else bass = .08 + .05*Math.sin(t/600);
  bassPulse += (bass - bassPulse) * .25;
  const r0 = w*.33*(1 + bassPulse*.05);
  vc.lineCap = 'round'; vc.lineWidth = Math.max(2, w/140);
  for (let i=0;i<N;i++){
    let v;
    if (analyser && !song.paused) v = freq[(i%(N/2))*2 + 2]/255;
    else v = .1 + .08*Math.sin(t/500 + i*.5);
    const len = v*w*.17 + 4, a = i/N*6.2832 - 1.5708;
    vc.strokeStyle = 'hsla(' + (250 + i/N*110) + ',90%,72%,' + (.35 + v*.65) + ')';
    vc.beginPath(); vc.moveTo(cx+Math.cos(a)*r0, cy+Math.sin(a)*r0); vc.lineTo(cx+Math.cos(a)*(r0+len), cy+Math.sin(a)*(r0+len)); vc.stroke();
  }
  $('bigName').style.transform = 'scale(' + (1 + bassPulse*.07).toFixed(3) + ')';
  requestAnimationFrame(drawViz);
}
requestAnimationFrame(drawViz);

/* ---------- music + gate + intro ---------- */
const song = $('song'), muteBtn = $('mute');
let musicOn = false;
if (SONG) song.src = SONG;
song.volume = .85;
function playSong(){
  if (!SONG) return Promise.resolve();
  if (actx && actx.state === 'suspended') actx.resume();
  return song.play().then(() => { musicOn = true; muteBtn.textContent = '🔊'; }).catch(() => { musicOn = false; muteBtn.textContent = '🔇'; });
}
playSong();                                    // works if the browser already allows autoplay

let opened = false;
function openGift(){
  if (opened) return; opened = true;
  $('gate').classList.add('gone');
  connectAnalyser();                           // only after a tap, so sound is never blocked
  playSong();
  muteBtn.classList.add('show'); $('dots').classList.add('show');
  runIntro();
}
function runIntro(){
  const intro = $('intro'), tx = $('introText');
  intro.classList.add('show');
  const seq = [['3',0],['2',850],['1',1700],['HAPPY BIRTHDAY<br>' + CFG.first_name.toUpperCase() + '!',2550]];
  seq.forEach(([txt, at], idx) => setTimeout(() => {
    tx.classList.remove('small'); tx.style.animation = 'none'; void tx.offsetWidth; tx.style.animation = '';
    tx.innerHTML = txt; if (idx === 3) tx.classList.add('small');
    if (idx === 3) showtime();
  }, at));
  setTimeout(() => intro.classList.add('fade'), 4300);
  setTimeout(() => { intro.classList.remove('show','fade'); }, 5200);
}
$('giftBtn').addEventListener('click', openGift);
$('openBtn').addEventListener('click', openGift);
muteBtn.addEventListener('click', () => {
  if (song.paused){ playSong(); } else { song.pause(); musicOn = false; muteBtn.textContent = '🔇'; }
});
document.addEventListener('visibilitychange', () => { if (document.hidden) song.pause(); else if (musicOn) song.play().catch(()=>{}); });

/* ---------- section dots (navigation) ---------- */
const sections = [...document.querySelectorAll('section')];
sections.forEach(sec => {
  const d = document.createElement('button'); d.className = 'dot'; d.title = sec.dataset.title || ''; d.setAttribute('aria-label', sec.dataset.title || 'section');
  d.addEventListener('click', () => sec.scrollIntoView({behavior:'smooth'}));
  $('dots').appendChild(d); sec._dot = d;
});
const dotIO = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting){
  sections.forEach(s => s._dot.classList.toggle('on', s === e.target)); } }), {root: scroller, threshold: .55});
sections.forEach(s => dotIO.observe(s));

/* ---------- scroll reveal ---------- */
const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting){ e.target.classList.add('in'); if (e.target.id === 'msgCard') startTyping(); }
}), {root: scroller, threshold: .15});
document.querySelectorAll('.rv').forEach(el => io.observe(el));

/* ---------- easter egg: tap the name 5 times ---------- */
let nameTaps = 0, nameT = null;
$('bigName').addEventListener('click', () => {
  nameTaps++; clearTimeout(nameT); nameT = setTimeout(() => nameTaps = 0, 1500);
  if (nameTaps >= 5){ nameTaps = 0; toast(CFG.secret_message, 5500); showtime(); }
});

/* ---------- typewriter message ---------- */
const body = $('msgBody');
CFG.message.forEach(() => body.appendChild(document.createElement('p')));
let typingStarted = false, skip = false;
async function startTyping(){
  if (typingStarted) return; typingStarted = true;
  const ps = body.querySelectorAll('p');
  for (let i=0;i<ps.length;i++){
    ps[i].classList.add('caret');
    const txt = CFG.message[i];
    for (let k=0;k<txt.length;k++){
      if (skip){ break; }
      ps[i].textContent = txt.slice(0,k+1);
      await new Promise(r => setTimeout(r, 22));
    }
    ps[i].textContent = txt; ps[i].classList.remove('caret');
  }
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

/* ---------- open-when letters ---------- */
CFG.letters.forEach(L => {
  const d = document.createElement('div'); d.className = 'card letter';
  const head = document.createElement('div'); head.className = 'head';
  const env = document.createElement('div'); env.className = 'env'; env.textContent = '✉️';
  const ttl = document.createElement('div'); ttl.className = 'ttl'; ttl.textContent = L.title;
  const ar = document.createElement('div'); ar.className = 'arrow'; ar.textContent = '▼';
  head.append(env, ttl, ar);
  const bd = document.createElement('div'); bd.className = 'body'; bd.textContent = L.text;
  d.append(head, bd);
  d.addEventListener('click', () => { const was = d.classList.contains('open');
    document.querySelectorAll('.letter.open').forEach(x => x.classList.remove('open'));
    if (!was){ d.classList.add('open'); const r = d.getBoundingClientRect(); burst(r.left + 40, r.top + 30, '#f4d58d', 18, 40); } });
  $('lettersList').appendChild(d);
});

/* ---------- balloon game ---------- */
const arena = $('arena'), TARGET = CFG.game_target;
let score = 0, gameOn = false, spawnT = null;
function updScore(){ $('score').textContent = score + ' / ' + TARGET; }
updScore();
function spawnBalloon(){
  const b = document.createElement('div'), gold = Math.random() < .12;
  b.className = 'balloon' + (gold ? ' gold' : ''); b.dataset.v = gold ? 3 : 1;
  const col = gold ? '#f4d58d' : COLORS[(Math.random()*5)|0];
  b.style.left = Math.random()*Math.max(arena.clientWidth-60,10) + 'px';
  b.style.setProperty('--c', col);
  b.style.setProperty('--d', (4.5 + Math.random()*3.5) + 's');
  b.style.setProperty('--h', (arena.clientHeight + 150) + 'px');
  b.addEventListener('pointerdown', e => {
    e.preventDefault(); if (!gameOn) return;
    burst(e.clientX, e.clientY, col, 18, 35); b.remove();
    score += +b.dataset.v; updScore();
    if (score >= TARGET) winGame();
  });
  b.addEventListener('animationend', () => b.remove());
  arena.appendChild(b);
}
function winGame(){
  gameOn = false; clearInterval(spawnT);
  arena.querySelectorAll('.balloon').forEach(b => b.remove());
  const m = $('arenaMsg'); m.style.display = 'flex';
  m.innerHTML = '🏆 BALLOON MASTER!<br>LEVEL ' + turning + ' COMPLETE';
  $('startBtn').textContent = '↻ PLAY AGAIN';
  showtime();
}
$('startBtn').addEventListener('click', () => {
  clearInterval(spawnT); arena.querySelectorAll('.balloon').forEach(b => b.remove());
  score = 0; updScore(); gameOn = true; $('arenaMsg').style.display = 'none';
  $('startBtn').textContent = '↻ RESTART';
  spawnBalloon(); spawnT = setInterval(spawnBalloon, 620);
});

/* ---------- scratch card ---------- */
const sc = $('scratch'), sx = sc.getContext('2d');
let scratching = false, scratchDone = false, moves = 0;
function initScratch(){
  if (scratchDone) return;
  const r = sc.getBoundingClientRect(); sc.width = Math.max(r.width,10); sc.height = Math.max(r.height,10);
  const g = sx.createLinearGradient(0,0,sc.width,sc.height);
  g.addColorStop(0,'#c9ccd6'); g.addColorStop(.5,'#f2f3f8'); g.addColorStop(1,'#a9adbb');
  sx.globalCompositeOperation = 'source-over'; sx.fillStyle = g; sx.fillRect(0,0,sc.width,sc.height);
  sx.fillStyle = 'rgba(80,60,130,.55)'; sx.font = '700 18px DM Sans, sans-serif'; sx.textAlign = 'center';
  sx.fillText('✨ SCRATCH HERE ✨', sc.width/2, sc.height/2 + 6);
}
function scratchAt(e){
  const r = sc.getBoundingClientRect();
  const x = (e.clientX - r.left) * sc.width / r.width, y = (e.clientY - r.top) * sc.height / r.height;
  sx.globalCompositeOperation = 'destination-out'; sx.beginPath(); sx.arc(x, y, 22, 0, 6.28); sx.fill();
  if (++moves % 10 === 0) checkScratch();
}
function checkScratch(){
  const d = sx.getImageData(0,0,sc.width,sc.height).data; let clear = 0, total = 0;
  for (let i=3;i<d.length;i+=64){ total++; if (d[i] < 40) clear++; }
  if (clear/total > .5 && !scratchDone){ scratchDone = true; sc.classList.add('done'); showtime(); toast('🎁 ' + CFG.scratch_text, 5000); }
}
sc.addEventListener('pointerdown', e => { scratching = true; sc.setPointerCapture(e.pointerId); scratchAt(e); });
sc.addEventListener('pointermove', e => { if (scratching) scratchAt(e); });
sc.addEventListener('pointerup', () => { scratching = false; checkScratch(); });
sc.addEventListener('pointercancel', () => scratching = false);
setTimeout(initScratch, 300);
document.fonts && document.fonts.ready.then(initScratch);

/* ---------- 22 wishes ---------- */
const orbs = $('orbs'); const openedW = new Set(); const totalW = CFG.wishes.length;
function updProgress(){ $('progress').textContent = openedW.size + ' / ' + totalW + ' WISHES OPENED'; }
CFG.wishes.forEach((w, i) => {
  const b = document.createElement('button'); b.className = 'orb'; b.textContent = i+1; b.setAttribute('aria-label','Wish ' + (i+1));
  b.addEventListener('click', () => {
    const box = $('wishBox'); box.textContent = w; box.classList.remove('pop'); void box.offsetWidth; box.classList.add('pop');
    b.classList.add('open'); openedW.add(i); updProgress();
    if (openedW.size === totalW) setTimeout(showtime, 600);
  });
  orbs.appendChild(b);
});
updProgress();

/* ---------- sky lantern ---------- */
function releaseLantern(){
  const inp = $('lanternInput'), text = inp.value.trim();
  if (!text){ toast('Type a wish first ✍️', 2000); return; }
  const l = document.createElement('div'); l.className = 'lantern';
  l.style.left = (10 + Math.random()*(innerWidth-110)) + 'px';
  l.style.setProperty('--d', (11 + Math.random()*4) + 's');
  const b = document.createElement('div'); b.className = 'lbody';
  const t = document.createElement('div'); t.className = 'ltext'; t.textContent = text;
  l.append(b, t); $('sky').appendChild(l);
  l.addEventListener('animationend', () => l.remove());
  inp.value = ''; toast('Your wish is floating up to the stars 🌠', 3000);
}
$('lanternBtn').addEventListener('click', releaseLantern);
$('lanternInput').addEventListener('keydown', e => { if (e.key === 'Enter') releaseLantern(); });

/* ---------- cake ---------- */
const candlesEl = $('candles'), candleCount = turning;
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
    $('granted').classList.add('show'); showtime();
  } else $('cakeStatus').textContent = left + ' candle' + (left>1?'s':'') + ' still burning…';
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
    song.volume = .12;
    $('cakeStatus').textContent = '🎤 Listening… take a deep breath and BLOW!';
    const loop = () => {
      an.getByteTimeDomainData(data);
      let s = 0; for (const v of data){ const d = (v-128)/128; s += d*d; }
      hot = Math.sqrt(s/data.length) > .22 ? hot+1 : 0;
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

/* ---------- finale ---------- */
$('againBtn').addEventListener('click', showtime);
$('topBtn').addEventListener('click', () => scroller.scrollTo({top:0,behavior:'smooth'}));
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
