"""
LEVEL 22  -  A retro arcade birthday game for H Vyasa Raja Rao
---------------------------------------------------------------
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

    # Fun player stats (0-100). Change names / numbers to match him!
    "stats": [
        ["CHILL", 80],
        ["HUMOR", 92],
        ["COURAGE", 88],
        ["LOYALTY", 100],
        ["APPETITE", 95],
    ],

    # Dialogue from you (one box per item, tap to continue)
    "message": [
        "Life gives us many relationships, but having a brother like you is something truly special.",
        "Through every laugh, every fight, every memory and every moment, you have been a part of my journey.",
        "I wish you endless happiness, the courage to chase your dreams, and success in everything you do.",
        "Never stop smiling. Never stop dreaming. Always keep shining.",
    ],

    # Trophies: [title, description]. Tap a locked trophy to unlock it.
    "achievements": [
        ["WELCOME TO EARTH", "Spawned on 17 December 2004. The game began."],
        ["STILL ALIVE", "Survived 22 years of exams, bad days and boss fights."],
        ["LOYAL PLAYER", "Always there for the people who matter."],
        ["BEST BROTHER", "Official title awarded by Sripada. No competition."],
        ["NEW CHAPTER", "Another level, another beautiful beginning."],
    ],

    "captions": [
        "A memory worth keeping forever 💜",
        "Moments that make life beautiful ✨",
        "The smiles we will always remember 💙",
        "Together through every chapter ❤️",
        "More memories, more adventures ahead 🌟",
    ],

    # Secret scrolls ("Open when..."). Write in your own words.
    "letters": [
        {
            "title": "OPEN WHEN YOU FEEL LOW",
            "text": "Hard days do not last, but brothers do. Whatever is weighing on you today, "
                    "remember that you have handled every bad day so far. Call me. I will listen.",
        },
        {
            "title": "OPEN WHEN YOU DOUBT YOURSELF",
            "text": "You are more capable than you think. Every big thing looked impossible before "
                    "someone did it. Take one small step today, and I will be cheering for you.",
        },
        {
            "title": "OPEN WHEN YOU WIN BIG",
            "text": "I knew you could do it! Celebrate properly and tell me first. "
                    "Whatever you reach, I will always be your proudest fan.",
        },
    ],

    "boss_name": "BAD LUCK",
    "boss_emoji": "👾",
    # The loot inside the chest. Write a real treat or promise you can keep!
    "loot_text": "One treat of your choice, on me! 🍕🎁",

    "secret_message": "🤫 SECRET FOUND! Whenever you need me, I am one call away.",
}

# =========================================================
# 2. PAGE SETUP (hides Streamlit chrome, makes the app full-screen)
# =========================================================

st.set_page_config(
    page_title=f"Level 22 | Happy Birthday {CONFIG['first_name']} 🎮",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
<style>
#MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stHeader"], [data-testid="stStatusWidget"] { display: none !important; }
html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] { background: #12062b !important; }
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
# 3. LOAD PHOTOS + MUSIC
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
# 4. THE GAME (HTML + CSS + JS)
# =========================================================

HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#12062b; --cyan:#00f0ff; --pink:#ff2e97; --yellow:#ffe14d; --green:#5dff8f; --ink:#1a0a33; --panel:rgba(12,4,32,.88);
  --px:'Press Start 2P',monospace; --vt:'VT323',monospace;
}
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}
html,body{height:100%;overflow:hidden;background:var(--bg);color:#fff;font-family:var(--vt);font-size:22px;line-height:1.25}
button{font-family:inherit}

/* ===== retro sunset scene ===== */
#scene{position:fixed;inset:0;z-index:0;overflow:hidden;
  background:linear-gradient(#12062b 0%,#2c0a55 38%,#8a1a7a 62%,#ff2e97 78%,#ffb347 100%)}
.stars{position:absolute;inset:0 0 40% 0;
  background-image:
   radial-gradient(2px 2px at 12% 20%,#fff,transparent),radial-gradient(2px 2px at 30% 60%,#fff,transparent),
   radial-gradient(2px 2px at 48% 15%,#cff,transparent),radial-gradient(2px 2px at 66% 45%,#fff,transparent),
   radial-gradient(2px 2px at 82% 25%,#fff,transparent),radial-gradient(2px 2px at 92% 70%,#cff,transparent),
   radial-gradient(2px 2px at 20% 85%,#fff,transparent),radial-gradient(2px 2px at 58% 80%,#fff,transparent);
  animation:twk 3s steps(2) infinite}
@keyframes twk{50%{opacity:.45}}
.sun{position:absolute;left:50%;bottom:33%;width:min(62vw,330px);aspect-ratio:1;transform:translateX(50%) translateX(-100%);
  border-radius:50%;background:linear-gradient(#ffe14d 10%,#ff6a3d 55%,#ff2e97);overflow:hidden}
.sun::after{content:"";position:absolute;left:0;right:0;bottom:0;height:55%;
  background:repeating-linear-gradient(transparent 0 7px,#8a1a7a 7px 11px)}
.floor{position:absolute;left:0;right:0;bottom:0;height:33%;background:#12062b;overflow:hidden;border-top:3px solid var(--cyan);
  box-shadow:0 -6px 30px rgba(0,240,255,.55)}
.grid{position:absolute;left:-60%;right:-60%;top:0;height:300%;
  background-image:linear-gradient(rgba(0,240,255,.55) 2px,transparent 2px),linear-gradient(90deg,rgba(255,46,151,.7) 2px,transparent 2px);
  background-size:56px 56px;transform:perspective(260px) rotateX(62deg);transform-origin:50% 0;animation:gridmove 1.1s linear infinite}
@keyframes gridmove{to{background-position:0 56px}}
#scan{position:fixed;inset:0;z-index:70;pointer-events:none;
  background:repeating-linear-gradient(rgba(0,0,0,0) 0 2px,rgba(0,0,0,.13) 2px 4px);mix-blend-mode:multiply}
#fx{position:fixed;inset:0;width:100%;height:100%;z-index:65;pointer-events:none}

/* ===== HUD ===== */
#hud{position:fixed;top:0;left:0;right:0;z-index:50;display:none;align-items:center;gap:10px;
  padding:max(8px,env(safe-area-inset-top)) 12px 8px;background:rgba(12,4,32,.9);border-bottom:4px solid var(--pink)}
#hud.show{display:flex}
.chip{font-family:var(--px);font-size:11px;background:var(--yellow);color:var(--ink);padding:8px 10px;box-shadow:3px 3px 0 var(--pink);white-space:nowrap}
#stageName{font-family:var(--px);font-size:9px;color:var(--cyan);flex:1;line-height:1.6;min-width:0}
#pips{display:flex;gap:4px}
.pip{width:10px;height:10px;background:#3b2a66}
.pip.on{background:var(--cyan);box-shadow:0 0 8px var(--cyan)}
.pip.done{background:var(--pink)}
#mute{width:40px;height:40px;border:3px solid var(--cyan);background:var(--bg);color:#fff;font-size:18px;cursor:pointer;flex:none}

/* ===== stage area ===== */
#stage{position:fixed;left:0;right:0;top:62px;bottom:78px;z-index:10;overflow-y:auto;overflow-x:hidden;display:none;
  -webkit-overflow-scrolling:touch;padding:16px 14px}
#stage.show{display:block}
.screen{display:none;max-width:640px;margin:0 auto}
.screen.active{display:block;animation:glitch .45s steps(6)}
@keyframes glitch{0%{transform:translateX(-14px) skewX(8deg);opacity:0}30%{transform:translateX(10px);opacity:.6}
  60%{transform:translateX(-5px) skewX(-4deg);opacity:1}100%{transform:none}}

.box{background:var(--panel);border:4px solid var(--cyan);box-shadow:6px 6px 0 var(--pink);padding:16px;margin-bottom:22px}
.center{text-align:center}
h1,h2,h3{font-family:var(--px);font-weight:400;line-height:1.5}
h1{font-size:clamp(14px,4.6vw,20px);color:var(--yellow);margin:10px 0}
h2{font-size:clamp(13px,4vw,17px);color:var(--yellow);margin-bottom:12px}
h3{font-size:11px;color:var(--cyan);margin-bottom:12px;letter-spacing:1px}
.tag{display:inline-block;font-family:var(--px);font-size:9px;background:var(--pink);padding:6px 8px;margin-bottom:8px}
.dim{color:#b8a8e8}
.pbtn{font-family:var(--px);font-size:11px;padding:13px 15px;background:var(--yellow);color:var(--ink);border:0;cursor:pointer;
  box-shadow:0 5px 0 #b8860b,0 0 0 3px var(--ink);transition:transform .08s,box-shadow .08s}
.pbtn:active{transform:translateY(4px);box-shadow:0 1px 0 #b8860b,0 0 0 3px var(--ink)}
.pbtn.alt{background:var(--cyan);box-shadow:0 5px 0 #008c99,0 0 0 3px var(--ink)}
.pbtn.pink{background:var(--pink);color:#fff;box-shadow:0 5px 0 #a00f5c,0 0 0 3px var(--ink)}
.pbtn[disabled]{opacity:.35;pointer-events:none}
.pbtn.pulse{animation:pb 1s steps(2) infinite}
@keyframes pb{50%{background:#fff}}
.row{display:flex;gap:12px;flex-wrap:wrap;justify-content:center;margin-top:14px}

/* ===== bottom nav ===== */
#nav{position:fixed;left:0;right:0;bottom:0;z-index:50;display:none;justify-content:space-between;align-items:center;gap:12px;
  padding:12px 14px max(12px,env(safe-area-inset-bottom));background:rgba(12,4,32,.92);border-top:4px solid var(--pink)}
#nav.show{display:flex}
#nav .pbtn{flex:1;max-width:260px}

/* ===== boot / press start ===== */
#boot{position:fixed;inset:0;z-index:90;display:flex;flex-direction:column;align-items:center;justify-content:center;
  background:#07021a;text-align:center;padding:24px;cursor:pointer;transition:opacity .6s}
#boot.gone{opacity:0;pointer-events:none}
.logo{font-family:var(--px);font-size:clamp(22px,8vw,48px);line-height:1.4;color:var(--yellow);
  text-shadow:4px 4px 0 var(--pink),8px 8px 0 var(--cyan)}
.logo small{display:block;font-size:.4em;color:var(--cyan);text-shadow:none;margin-top:14px;letter-spacing:2px}
#press{font-family:var(--px);font-size:clamp(11px,3.4vw,14px);margin-top:44px;animation:blink 1s steps(2) infinite}
@keyframes blink{50%{opacity:0}}
#bootLines{margin-top:30px;font-size:22px;color:var(--green);min-height:96px;text-align:left}
#loadbar{width:min(78vw,320px);height:22px;border:4px solid var(--cyan);margin:12px auto 0;display:none;padding:2px}
#loadfill{height:100%;width:0;background:var(--pink)}
.coin{font-size:46px;margin-bottom:18px;animation:spin 1.2s steps(8) infinite}
@keyframes spin{50%{transform:scaleX(.1)}}

/* ===== player ===== */
.avatar{width:104px;height:104px;margin:0 auto 6px;display:flex;align-items:center;justify-content:center;font-size:62px;
  border:4px solid var(--yellow);background:linear-gradient(#3a0f5c,#12062b);cursor:pointer;image-rendering:pixelated;
  box-shadow:inset 0 0 0 4px #12062b}
.avatar:active{transform:scale(.94)}
.lv{font-family:var(--px);font-size:clamp(26px,9vw,40px);color:var(--cyan);text-shadow:3px 3px 0 var(--pink)}
.bar{height:22px;border:4px solid #fff;background:#1a0a33;padding:2px;margin:6px 0}
.fill{height:100%;width:0;transition:width 1.3s steps(14)}
.fill.xp{background:repeating-linear-gradient(90deg,var(--green) 0 10px,#2fbd62 10px 14px)}
.fill.st{background:repeating-linear-gradient(90deg,var(--pink) 0 10px,#c21e72 10px 14px)}
.statrow{display:flex;justify-content:space-between;font-size:22px}
#lvlTimer{font-family:var(--px);font-size:11px;color:var(--yellow);margin-top:10px;line-height:1.7}
.bigtxt{font-family:var(--px);font-size:clamp(12px,3.8vw,16px);color:var(--green);word-break:break-all;line-height:1.6}

/* ===== dialogue ===== */
.npc{display:flex;gap:14px;align-items:flex-end;margin-bottom:12px}
.portrait{width:76px;height:76px;flex:none;border:4px solid var(--yellow);background:#2a0f55;font-size:44px;display:flex;
  align-items:center;justify-content:center}
.dlg{cursor:pointer;min-height:190px;position:relative;border-color:var(--yellow);box-shadow:6px 6px 0 var(--cyan)}
.dlg .who{font-family:var(--px);font-size:10px;color:var(--pink);margin-bottom:10px}
#dlgText{font-size:clamp(22px,5.6vw,27px);line-height:1.3;min-height:120px}
#dlgNext{position:absolute;right:14px;bottom:10px;font-family:var(--px);font-size:12px;color:var(--yellow);animation:blink .8s steps(2) infinite}

/* ===== trophies ===== */
.trophy{display:flex;gap:14px;align-items:center;cursor:pointer;margin-bottom:16px;position:relative}
.trophy .ic{width:58px;height:58px;flex:none;font-size:34px;display:flex;align-items:center;justify-content:center;border:4px solid #55467f;background:#241347;filter:grayscale(1)}
.trophy .tt{font-family:var(--px);font-size:11px;color:#7d6ea8;line-height:1.7}
.trophy .td{font-size:21px;color:#7d6ea8}
.trophy.unlocked .ic{border-color:var(--yellow);background:#3b2a66;filter:none;animation:pop .5s steps(5)}
.trophy.unlocked .tt{color:var(--yellow)}
.trophy.unlocked .td{color:#fff}
.trophy.unlocked{border-color:var(--yellow)}
@keyframes pop{0%{transform:scale(.4)}60%{transform:scale(1.25)}100%{transform:scale(1)}}

/* ===== memories ===== */
.saves{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.save{background:#1a0a33;border:4px solid var(--cyan);padding:8px;cursor:pointer;box-shadow:4px 4px 0 var(--pink)}
.save .sl{font-family:var(--px);font-size:8px;color:var(--yellow);margin-bottom:6px}
.save img,.save .ph{width:100%;aspect-ratio:1;object-fit:cover;display:block;border:3px solid #fff;background:#3b2a66}
.save .ph{display:flex;align-items:center;justify-content:center;text-align:center;padding:8px;font-size:18px;color:#b8a8e8}
.save .cp{font-size:19px;margin-top:6px;line-height:1.1;color:#dcd2ff}
.save:nth-child(5){grid-column:1 / -1}
#lightbox{position:fixed;inset:0;z-index:95;background:rgba(7,2,26,.96);display:none;align-items:center;justify-content:center;padding:16px}
#lightbox.show{display:flex}
#lightbox img{max-width:100%;max-height:90dvh;border:6px solid var(--yellow);box-shadow:8px 8px 0 var(--pink)}

/* ===== scrolls ===== */
.scroll{cursor:pointer;padding:0;margin-bottom:16px}
.scroll .head{display:flex;gap:12px;align-items:center;padding:16px}
.scroll .ic{font-size:30px}
.scroll .tt{font-family:var(--px);font-size:10px;line-height:1.7;color:var(--yellow);flex:1}
.scroll .bd{max-height:0;overflow:hidden;padding:0 16px;font-size:23px;line-height:1.3;transition:max-height .5s,padding .5s}
.scroll.open .bd{max-height:420px;padding:0 16px 18px}
.scroll.open{border-color:var(--yellow);box-shadow:6px 6px 0 var(--cyan)}

/* ===== boss ===== */
#arena{position:relative;height:300px;overflow:hidden;user-select:none;touch-action:manipulation}
.bossname{font-family:var(--px);font-size:11px;color:var(--pink);text-align:center;margin-bottom:6px;line-height:1.6}
#boss{position:absolute;left:50%;top:48%;font-size:112px;transform:translate(-50%,-50%);cursor:pointer;animation:bob 1.2s steps(4) infinite;
  filter:drop-shadow(0 0 14px var(--pink))}
#boss.hit{animation:none;filter:brightness(3) drop-shadow(0 0 14px #fff)}
#boss.dead{animation:die .9s steps(8) forwards}
@keyframes bob{0%,100%{transform:translate(-50%,-50%)}50%{transform:translate(-50%,-58%)}}
@keyframes die{to{transform:translate(-50%,-50%) scale(2.4) rotate(40deg);opacity:0}}
.shake{animation:shk .25s steps(4)}
@keyframes shk{25%{transform:translate(-6px,3px)}50%{transform:translate(6px,-3px)}75%{transform:translate(-4px,-2px)}}
.dmg{position:absolute;font-family:var(--px);font-size:15px;color:var(--yellow);text-shadow:2px 2px 0 #000;pointer-events:none;animation:flo .8s steps(8) forwards;z-index:3}
@keyframes flo{to{transform:translateY(-60px);opacity:0}}
#chest{display:none;font-size:104px;cursor:pointer;animation:bob 1s steps(4) infinite;text-align:center;margin:6px 0}
#loot{display:none;font-size:25px;line-height:1.3;color:var(--yellow)}
.combo{font-family:var(--px);font-size:11px;color:var(--green);text-align:center;margin-top:6px;min-height:18px}

/* ===== cake ===== */
.cake{position:relative;width:min(300px,78vw);margin:22px auto 6px}
.candles{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 7px;padding:0 10px;min-height:72px;align-items:flex-end}
.candle{width:10px;height:30px;background:repeating-linear-gradient(180deg,#fff 0 6px,var(--pink) 6px 12px);position:relative;cursor:pointer}
.flame{position:absolute;left:50%;bottom:100%;width:10px;height:14px;margin-left:-5px;margin-bottom:3px;background:var(--yellow);
  box-shadow:0 -4px 0 #ff9a3d,0 0 10px 3px rgba(255,200,60,.8);animation:fl .3s steps(2) infinite}
@keyframes fl{50%{transform:translateY(-2px) scaleY(1.15)}}
.candle.out .flame{display:none}
.tier{height:44px;margin:0 auto}
.tier.t1{width:60%;background:var(--pink);border:4px solid #fff}
.tier.t2{width:82%;background:var(--cyan);border:4px solid #fff;border-top:0}
.tier.t3{width:100%;background:var(--yellow);border:4px solid #fff;border-top:0}
#cakeStatus{margin-top:14px;min-height:56px;color:var(--cyan);font-size:23px;text-align:center}
#levelup{position:fixed;inset:0;z-index:92;display:none;flex-direction:column;align-items:center;justify-content:center;text-align:center;
  background:rgba(7,2,26,.93);padding:20px;cursor:pointer}
#levelup.show{display:flex}
#levelup .big{font-family:var(--px);font-size:clamp(28px,10vw,64px);color:var(--yellow);text-shadow:4px 4px 0 var(--pink),8px 8px 0 var(--cyan);
  animation:blink .6s steps(2) infinite;line-height:1.4}
#levelup .num{font-family:var(--px);font-size:clamp(70px,28vw,170px);color:var(--cyan);text-shadow:6px 6px 0 var(--pink);margin:10px 0}

/* ===== credits ===== */
.credits{text-align:center;padding:10px 0 20px}
.cl{opacity:0;animation:cin .7s steps(6) forwards;animation-delay:calc(var(--i) * .85s);margin-bottom:14px}
@keyframes cin{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
.cl .k{font-family:var(--px);font-size:9px;color:var(--cyan);letter-spacing:2px;margin-bottom:6px}
.cl .v{font-family:var(--px);font-size:clamp(13px,4.2vw,18px);color:var(--yellow);line-height:1.6}
.cl .big{font-family:var(--px);font-size:clamp(14px,5vw,22px);color:var(--pink);line-height:1.7;text-shadow:2px 2px 0 var(--cyan)}

#toast{position:fixed;left:50%;bottom:96px;transform:translateX(-50%);z-index:96;background:var(--ink);border:4px solid var(--yellow);
  box-shadow:5px 5px 0 var(--pink);color:var(--yellow);padding:12px 16px;max-width:90vw;text-align:center;font-size:22px;line-height:1.2;
  display:none}
#toast.show{display:block;animation:glitch .3s steps(4)}
</style>
</head>
<body>

<div id="scene"><div class="stars"></div><div class="sun"></div><div class="floor"><div class="grid"></div></div></div>
<canvas id="fx"></canvas>
<div id="scan"></div>
<audio id="song" loop preload="auto" playsinline></audio>

<!-- BOOT -->
<div id="boot">
  <div class="coin">🪙</div>
  <div class="logo">LEVEL <span id="logoLv">22</span><small>A BIRTHDAY GAME FOR <span id="logoName"></span></small></div>
  <div id="press">▶ PRESS START ◀</div>
  <div id="bootLines"></div>
  <div id="loadbar"><div id="loadfill"></div></div>
</div>

<!-- HUD -->
<div id="hud">
  <div class="chip" id="hudLv">LV 22</div>
  <div id="stageName"></div>
  <div id="pips"></div>
  <button id="mute" aria-label="Toggle sound">🔊</button>
</div>

<main id="stage">

  <!-- 1 PLAYER -->
  <div class="screen" data-name="PLAYER SELECT">
    <div class="box center">
      <div class="tag">PLAYER 1</div>
      <div class="avatar" id="avatar">😎</div>
      <h1 id="pName"></h1>
      <div class="dim">CLASS: LEGENDARY BROTHER</div>
      <div style="margin-top:14px"><span class="lv" id="lvNow"></span></div>
      <div class="bar"><div class="fill xp" id="xpFill"></div></div>
      <div id="xpTxt" class="dim"></div>
      <div id="lvlTimer"></div>
    </div>
    <div class="box">
      <h3>★ PLAYER STATS ★</h3>
      <div id="stats"></div>
    </div>
    <div class="box center">
      <h3>⏱ TOTAL PLAY TIME</h3>
      <div class="bigtxt" id="pDays"></div>
      <div class="dim" style="margin-top:6px">…and the clock is still running</div>
      <div class="bigtxt" id="pSecs" style="margin-top:8px"></div>
    </div>
  </div>

  <!-- 2 DIALOGUE -->
  <div class="screen" data-name="INCOMING MESSAGE">
    <div class="npc"><div class="portrait">🧑‍💻</div><div class="tag" id="npcTag"></div></div>
    <div class="box dlg" id="dlg">
      <div class="who" id="dlgWho"></div>
      <div id="dlgText"></div>
      <div id="dlgNext">▼</div>
    </div>
    <div class="dim center">TAP THE BOX TO CONTINUE</div>
  </div>

  <!-- 3 TROPHIES -->
  <div class="screen" data-name="TROPHY ROOM">
    <h2 class="center">🏆 TROPHY ROOM</h2>
    <div class="dim center" style="margin-bottom:16px">TAP EACH LOCKED TROPHY TO UNLOCK IT</div>
    <div id="trophies"></div>
    <div class="center bigtxt" id="trophyCount"></div>
  </div>

  <!-- 4 MEMORIES -->
  <div class="screen" data-name="MEMORY CARDS">
    <h2 class="center">💾 LOAD MEMORY</h2>
    <div class="dim center" style="margin-bottom:16px">TAP A SAVE FILE TO OPEN IT</div>
    <div class="saves" id="saves"></div>
  </div>

  <!-- 5 SCROLLS -->
  <div class="screen" data-name="SECRET SCROLLS">
    <h2 class="center">📜 SECRET SCROLLS</h2>
    <div class="dim center" style="margin-bottom:16px">SEALED FOR THE RIGHT MOMENT. TAP TO OPEN.</div>
    <div id="scrolls"></div>
  </div>

  <!-- 6 BOSS -->
  <div class="screen" data-name="BOSS FIGHT">
    <div class="box">
      <div class="bossname" id="bossName"></div>
      <div class="bar"><div class="fill st" id="bossHp" style="width:100%;transition:width .15s steps(3)"></div></div>
      <div id="arena"><div id="boss"></div></div>
      <div class="combo" id="combo">TAP THE BOSS TO ATTACK!</div>
      <div id="chest" role="button">🎁</div>
      <div id="loot" class="center"></div>
    </div>
  </div>

  <!-- 7 CAKE -->
  <div class="screen" data-name="FINAL LEVEL">
    <h2 class="center">🎂 MAKE A WISH</h2>
    <div class="dim center">BLOW INTO THE MIC, OR TAP THE FLAMES</div>
    <div class="cake">
      <div class="candles" id="candles"></div>
      <div class="tier t1"></div><div class="tier t2"></div><div class="tier t3"></div>
    </div>
    <div class="row">
      <button class="pbtn" id="blowBtn">🎤 BLOW</button>
      <button class="pbtn alt" id="relightBtn">🔥 RELIGHT</button>
    </div>
    <div id="cakeStatus"></div>
  </div>

  <!-- 8 CREDITS -->
  <div class="screen" data-name="CREDITS">
    <div class="credits" id="credits"></div>
    <div class="row">
      <button class="pbtn pink" id="againBtn">🎆 FIREWORKS</button>
      <button class="pbtn alt" id="replayBtn">↻ PLAY AGAIN</button>
    </div>
  </div>
</main>

<div id="nav">
  <button class="pbtn alt" id="backBtn">◀ BACK</button>
  <button class="pbtn" id="nextBtn">NEXT ▶</button>
</div>

<div id="levelup"><div class="big">LEVEL UP!</div><div class="num" id="luNum">22</div><div class="dim">TAP TO CONTINUE</div></div>
<div id="lightbox"><img alt="Memory"></div>
<div id="toast"></div>

<script>
const CFG = __CFG__;
const PHOTOS = __PHOTOS__;
const SONG = __SONG__;

const $ = id => document.getElementById(id);
const pad = n => String(n).padStart(2,'0');
const ordinal = n => { const s=['th','st','nd','rd'], v=n%100; return n+(s[(v-20)%10]||s[v]||s[0]); };
const COLORS = ['#ffe14d','#ff2e97','#00f0ff','#5dff8f','#ffffff','#ff9a3d'];
const MONTHS = ['JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY','AUGUST','SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER'];

function toast(msg, ms = 3500){
  const t = $('toast'); t.textContent = msg; t.classList.remove('show'); void t.offsetWidth; t.classList.add('show');
  clearTimeout(toast._t); toast._t = setTimeout(() => t.classList.remove('show'), ms);
}

/* ---------- dates ---------- */
const dob = new Date(CFG.dob[0], CFG.dob[1]-1, CFG.dob[2]);
const now0 = new Date();
let bYear = now0.getFullYear();
if (now0 >= new Date(bYear, CFG.birthday_month-1, CFG.birthday_day+1)) bYear += 1;
const bday = new Date(bYear, CFG.birthday_month-1, CFG.birthday_day);
const prevBday = new Date(bYear-1, CFG.birthday_month-1, CFG.birthday_day);
const turning = bYear - CFG.dob[0];

$('logoLv').textContent = turning;
$('logoName').textContent = CFG.first_name.toUpperCase();
$('hudLv').textContent = 'LV ' + turning;
$('luNum').textContent = turning;
$('pName').textContent = CFG.full_name.toUpperCase();
$('npcTag').textContent = 'FROM ' + CFG.from_name.toUpperCase();
$('dlgWho').textContent = CFG.from_name.toUpperCase() + ' (YOUR BROTHER)';
$('bossName').textContent = 'BOSS: ' + CFG.boss_name + '  ·  LV.99';
$('boss').textContent = CFG.boss_emoji;

/* ---------- sound effects (tiny chiptune synth) ---------- */
let sctx = null, muted = false;
function tone(f, d = .1, type = 'square', v = .05, when = 0){
  if (muted) return;
  try{
    sctx = sctx || new (window.AudioContext || window.webkitAudioContext)();
    if (sctx.state === 'suspended') sctx.resume();
    const o = sctx.createOscillator(), g = sctx.createGain(), t = sctx.currentTime + when;
    o.type = type; o.frequency.value = f; g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.0001, t + d);
    o.connect(g); g.connect(sctx.destination); o.start(t); o.stop(t + d + .02);
  } catch(e){}
}
const sfx = {
  tap:  () => tone(520, .06),
  blip: () => tone(880, .025, 'square', .025),
  coin: () => { tone(988, .08); tone(1319, .28, 'square', .05, .08); },
  hit:  () => { tone(150, .12, 'sawtooth', .08); tone(95, .16, 'sawtooth', .06, .05); },
  win:  () => [523,659,784,1047,1319].forEach((f,i) => tone(f, .2, 'square', .05, i*.11)),
  next: () => { tone(440, .06); tone(660, .09, 'square', .05, .06); },
};

/* ---------- particles: pixel confetti + fireworks ---------- */
const fx = $('fx'), fc = fx.getContext('2d');
let parts = [], running = false;
function sizeFx(){ fx.width = innerWidth; fx.height = innerHeight; }
sizeFx(); addEventListener('resize', sizeFx);
function confetti(n = 150){
  for (let i=0;i<n;i++){
    const left = i%2===0;
    parts.push({t:'c',x:left?0:fx.width,y:fx.height*.8,vx:(left?1:-1)*(Math.random()*9+3),vy:-(Math.random()*16+7),g:.3,
      s:Math.random()*8+5,c:COLORS[(Math.random()*COLORS.length)|0],life:190});
  }
  go();
}
function burst(x, y, col, n = 44, life = 55){
  col = col || COLORS[(Math.random()*COLORS.length)|0];
  for (let i=0;i<n;i++){
    const a = Math.random()*6.28, sp = Math.random()*5+1.5;
    parts.push({t:'f',x,y,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,g:.06,s:Math.random()*4+3,c:col,life,max:life});
  }
  go();
}
function firework(x, y){ burst(x ?? Math.random()*fx.width, y ?? Math.random()*fx.height*.5 + 60, null, 56, 62); }
function showtime(){ confetti(150); for (let i=0;i<5;i++) setTimeout(() => firework(), i*330); sfx.win(); }
function go(){ if (!running){ running = true; requestAnimationFrame(loopFx); } }
function loopFx(){
  fc.clearRect(0,0,fx.width,fx.height);
  parts = parts.filter(p => p.life > 0 && p.y < fx.height + 30);
  for (const p of parts){
    p.life--; p.vy += p.g; p.x += p.vx; p.y += p.vy; p.vx *= .99;
    fc.globalAlpha = p.t === 'f' ? Math.max(p.life/p.max, 0) : 1;
    fc.fillStyle = p.c; fc.fillRect(Math.round(p.x), Math.round(p.y), p.s, p.s);
  }
  fc.globalAlpha = 1;
  if (parts.length) requestAnimationFrame(loopFx); else { running = false; fc.clearRect(0,0,fx.width,fx.height); }
}

/* ---------- music ---------- */
const song = $('song'), muteBtn = $('mute');
let musicOn = false;
if (SONG) song.src = SONG;
song.volume = .8;
function playSong(){
  if (!SONG) return Promise.resolve();
  return song.play().then(() => { musicOn = true; }).catch(() => { musicOn = false; });
}
playSong();                                         // works if the browser already allows autoplay
muteBtn.addEventListener('click', () => {
  muted = !muted;
  if (muted){ song.pause(); musicOn = false; muteBtn.textContent = '🔇'; }
  else { playSong(); muteBtn.textContent = '🔊'; sfx.tap(); }
});
document.addEventListener('visibilitychange', () => { if (document.hidden) song.pause(); else if (musicOn && !muted) song.play().catch(()=>{}); });

/* ---------- stages / navigation ---------- */
const screens = [...document.querySelectorAll('.screen')];
const TOTAL = screens.length;
let cur = -1;
const entered = new Set();
screens.forEach(() => { const p = document.createElement('div'); p.className = 'pip'; $('pips').appendChild(p); });

function go_(i){
  i = Math.max(0, Math.min(TOTAL-1, i));
  screens.forEach((s,k) => s.classList.toggle('active', k === i));
  cur = i;
  $('stage').scrollTop = 0;
  $('stageName').innerHTML = 'STAGE ' + (i+1) + '/' + TOTAL + '<br>' + screens[i].dataset.name;
  [...$('pips').children].forEach((p,k) => { p.className = 'pip' + (k === i ? ' on' : (k < i ? ' done' : '')); });
  $('backBtn').disabled = i === 0;
  $('nextBtn').style.visibility = i === TOTAL-1 ? 'hidden' : 'visible';
  $('nextBtn').classList.remove('pulse');
  const first = !entered.has(i); entered.add(i);
  if (i === 0) animateBars();
  if (i === 1 && first) startDialogue();
  if (i === 7) buildCredits();
}
$('nextBtn').addEventListener('click', () => { sfx.next(); go_(cur+1); });
$('backBtn').addEventListener('click', () => { sfx.next(); go_(cur-1); });

/* ---------- BOOT ---------- */
let started = false;
$('boot').addEventListener('click', () => {
  if (started) return; started = true;
  sfx.coin(); playSong();
  $('press').style.display = 'none'; $('loadbar').style.display = 'block';
  const lines = ['> LOADING BIRTHDAY.EXE ...','> LOADING MEMORIES ...','> LOADING LOVE ...','> PLAYER ' + CFG.first_name.toUpperCase() + ' FOUND!'];
  const bl = $('bootLines'); let li = 0;
  const t = setInterval(() => { bl.innerHTML += (li ? '<br>' : '') + lines[li]; sfx.blip(); li++; if (li >= lines.length) clearInterval(t); }, 520);
  let pct = 0;
  const lt = setInterval(() => {
    pct += 4; $('loadfill').style.width = Math.min(pct,100) + '%';
    if (pct >= 100){ clearInterval(lt);
      setTimeout(() => {
        $('boot').classList.add('gone');
        $('hud').classList.add('show'); $('stage').classList.add('show'); $('nav').classList.add('show');
        go_(0); showtime();
      }, 350); }
  }, 80);
});

/* ---------- PLAYER ---------- */
const barsDone = {v:false};
function animateBars(){
  setTimeout(() => {
    $('xpFill').style.width = xpPct + '%';
    document.querySelectorAll('.fill.st[data-w]').forEach(f => f.style.width = f.dataset.w + '%');
  }, 150);
}
let xpPct = 0;
function tick(){
  const now = new Date();
  const reached = now >= bday;
  const lvNow = reached ? turning : turning - 1;
  $('lvNow').textContent = 'LV ' + lvNow;
  const p = reached ? 100 : Math.max(0, Math.min(100, (now - prevBday) / (bday - prevBday) * 100));
  xpPct = p;
  if (cur === 0) $('xpFill').style.width = p + '%';
  $('xpTxt').textContent = reached ? 'XP: MAX · LEVEL UP COMPLETE!' : 'XP TO NEXT LEVEL: ' + p.toFixed(4) + '%';
  if (reached) $('lvlTimer').innerHTML = '🎉 TODAY IS YOUR BIRTHDAY!<br>LEVEL ' + turning + ' UNLOCKED 🎉';
  else {
    const d = bday - now;
    $('lvlTimer').innerHTML = 'LEVEL ' + turning + ' IN<br>' + pad(Math.floor(d/36e5)) + ':' + pad(Math.floor(d%36e5/6e4)) + ':' + pad(Math.floor(d%6e4/1e3));
  }
  const diff = now - dob;
  $('pDays').textContent = Math.floor(diff/864e5).toLocaleString('en-IN') + ' DAYS';
  $('pSecs').textContent = Math.floor(diff/1e3).toLocaleString('en-IN') + ' SECONDS';
}
tick(); setInterval(tick, 1000);

CFG.stats.forEach(([n, v]) => {
  const d = document.createElement('div');
  d.innerHTML = '<div class="statrow"><span></span><span></span></div><div class="bar"><div class="fill st" data-w="' + v + '"></div></div>';
  d.querySelectorAll('span')[0].textContent = n; d.querySelectorAll('span')[1].textContent = v;
  $('stats').appendChild(d);
});
let avTaps = 0, avT = null;
$('avatar').addEventListener('click', () => {
  sfx.tap(); const faces = ['😎','🤩','😂','🥳','😴','🤓','😇']; $('avatar').textContent = faces[(Math.random()*faces.length)|0];
  avTaps++; clearTimeout(avT); avT = setTimeout(() => avTaps = 0, 1500);
  if (avTaps >= 7){ avTaps = 0; toast(CFG.secret_message, 5500); showtime(); }
});

/* ---------- DIALOGUE ---------- */
const lines = CFG.message.concat(['HAPPY ' + ordinal(turning).toUpperCase() + ' BIRTHDAY, ' + CFG.first_name.toUpperCase() + '! ❤️']);
let dIdx = 0, dTyping = false, dTok = 0, dDone = false;
async function typeLine(){
  const tok = ++dTok, txt = lines[dIdx], el = $('dlgText');
  dTyping = true; el.textContent = ''; $('dlgNext').style.visibility = 'hidden';
  for (let k=0;k<txt.length;k++){
    if (tok !== dTok) return;
    el.textContent = txt.slice(0,k+1);
    if (k%3 === 0) sfx.blip();
    await new Promise(r => setTimeout(r, 24));
  }
  if (tok === dTok){ dTyping = false; $('dlgNext').style.visibility = 'visible';
    if (dIdx === lines.length-1){ dDone = true; $('nextBtn').classList.add('pulse'); showtime(); } }
}
function startDialogue(){ dIdx = 0; typeLine(); }
$('dlg').addEventListener('click', () => {
  if (dTyping){ dTok++; dTyping = false; $('dlgText').textContent = lines[dIdx]; $('dlgNext').style.visibility = 'visible';
    if (dIdx === lines.length-1){ dDone = true; $('nextBtn').classList.add('pulse'); } return; }
  if (dIdx < lines.length-1){ dIdx++; sfx.tap(); typeLine(); }
});

/* ---------- TROPHIES ---------- */
let unlocked = 0;
const tList = $('trophies'), TT = CFG.achievements.length;
function updTrophy(){ $('trophyCount').textContent = unlocked + ' / ' + TT + ' UNLOCKED'; }
CFG.achievements.forEach(([title, desc], i) => {
  const d = document.createElement('div'); d.className = 'box trophy';
  d.innerHTML = '<div class="ic">🔒</div><div><div class="tt"></div><div class="td"></div></div>';
  d.querySelector('.tt').textContent = '???  LOCKED'; d.querySelector('.td').textContent = 'TAP TO UNLOCK';
  d.addEventListener('click', () => {
    if (d.classList.contains('unlocked')) return;
    d.classList.add('unlocked'); d.querySelector('.ic').textContent = ['🏆','⭐','🛡️','👑','🚀'][i % 5];
    d.querySelector('.tt').textContent = title; d.querySelector('.td').textContent = desc;
    unlocked++; updTrophy(); sfx.coin(); const r = d.getBoundingClientRect(); burst(r.left + 40, r.top + 30, '#ffe14d', 30, 40);
    if (unlocked === TT){ toast('🏆 ALL TROPHIES UNLOCKED!'); showtime(); }
  });
  tList.appendChild(d);
});
updTrophy();

/* ---------- MEMORIES ---------- */
const savesEl = $('saves'), nPhotos = Math.max(PHOTOS.length, 5);
for (let i=0;i<nPhotos;i++){
  const d = document.createElement('div'); d.className = 'save';
  const lab = document.createElement('div'); lab.className = 'sl'; lab.textContent = 'SAVE FILE ' + pad(i+1); d.appendChild(lab);
  if (PHOTOS[i]){ const im = document.createElement('img'); im.src = PHOTOS[i]; im.alt = 'Memory ' + (i+1); im.loading = 'lazy'; d.appendChild(im);
    d.addEventListener('click', () => { sfx.coin(); $('lightbox').querySelector('img').src = PHOTOS[i]; $('lightbox').classList.add('show'); }); }
  else { const ph = document.createElement('div'); ph.className = 'ph'; ph.textContent = 'ADD photo' + (i+1) + '.jpeg'; d.appendChild(ph); }
  const cp = document.createElement('div'); cp.className = 'cp'; cp.textContent = CFG.captions[i % CFG.captions.length]; d.appendChild(cp);
  savesEl.appendChild(d);
}
$('lightbox').addEventListener('click', () => $('lightbox').classList.remove('show'));

/* ---------- SCROLLS ---------- */
CFG.letters.forEach(L => {
  const d = document.createElement('div'); d.className = 'box scroll';
  d.innerHTML = '<div class="head"><div class="ic">📜</div><div class="tt"></div><div class="ic">▼</div></div><div class="bd"></div>';
  d.querySelector('.tt').textContent = L.title; d.querySelector('.bd').textContent = L.text;
  d.addEventListener('click', () => {
    const was = d.classList.contains('open');
    document.querySelectorAll('.scroll.open').forEach(x => x.classList.remove('open'));
    if (!was){ d.classList.add('open'); sfx.coin(); }
  });
  $('scrolls').appendChild(d);
});

/* ---------- BOSS FIGHT ---------- */
let hp = 100, hits = 0, combo = 0, lastHit = 0, bossDead = false;
const boss = $('boss'), arena = $('arena');
function attack(e){
  if (bossDead) return;
  const now = Date.now(); combo = (now - lastHit < 700) ? combo + 1 : 1; lastHit = now;
  const dmg = Math.floor(Math.random()*6) + 4 + Math.min(combo, 6);
  hp = Math.max(0, hp - dmg); hits++;
  $('bossHp').style.width = hp + '%';
  const r = arena.getBoundingClientRect();
  const d = document.createElement('div'); d.className = 'dmg'; d.textContent = '-' + dmg;
  d.style.left = (e.clientX - r.left - 14) + 'px'; d.style.top = (e.clientY - r.top - 20) + 'px'; arena.appendChild(d);
  setTimeout(() => d.remove(), 850);
  boss.classList.add('hit'); setTimeout(() => boss.classList.remove('hit'), 90);
  arena.classList.remove('shake'); void arena.offsetWidth; arena.classList.add('shake');
  burst(e.clientX, e.clientY, '#ffe14d', 10, 25); sfx.hit();
  $('combo').textContent = combo > 2 ? 'COMBO x' + combo + '!' : 'KEEP TAPPING!';
  if (hp <= 0) defeatBoss();
}
boss.addEventListener('pointerdown', e => { e.preventDefault(); attack(e); });
function defeatBoss(){
  bossDead = true; boss.classList.add('dead'); $('combo').textContent = 'K.O.! BOSS DEFEATED IN ' + hits + ' HITS!';
  const r = boss.getBoundingClientRect(); for (let i=0;i<5;i++) setTimeout(() => burst(r.left + r.width/2, r.top + r.height/2, null, 40, 50), i*120);
  sfx.win();
  setTimeout(() => { arena.style.display = 'none'; $('chest').style.display = 'block'; $('combo').textContent = 'TAP THE CHEST FOR YOUR LOOT!'; }, 1100);
}
$('chest').addEventListener('click', () => {
  $('chest').textContent = '✨'; setTimeout(() => { $('chest').style.display = 'none'; }, 350);
  const l = $('loot'); l.style.display = 'block'; l.innerHTML = '<div class="tag">LEGENDARY LOOT</div><br>'; const t = document.createElement('div'); t.textContent = CFG.loot_text; l.appendChild(t);
  $('combo').textContent = 'LOOT ACQUIRED!'; showtime(); $('nextBtn').classList.add('pulse');
});

/* ---------- CAKE (final level) ---------- */
const candlesEl = $('candles'), candleCount = turning;
for (let i=0;i<candleCount;i++){
  const c = document.createElement('div'); c.className = 'candle'; c.innerHTML = '<div class="flame"></div>';
  c.addEventListener('click', () => { if (!c.classList.contains('out')){ c.classList.add('out'); sfx.blip(); checkAllOut(); } });
  candlesEl.appendChild(c);
}
$('cakeStatus').textContent = candleCount + ' CANDLES LIT. MAKE A WISH!';
let micStream = null, micCtx = null, micRaf = null;
function checkAllOut(){
  const left = candlesEl.querySelectorAll('.candle:not(.out)').length;
  if (left === 0){
    stopMic(); $('cakeStatus').textContent = 'WISH ACCEPTED!';
    setTimeout(() => { $('levelup').classList.add('show'); showtime(); }, 500);
  } else $('cakeStatus').textContent = left + ' CANDLE' + (left>1?'S':'') + ' STILL BURNING…';
}
$('levelup').addEventListener('click', () => { $('levelup').classList.remove('show'); $('nextBtn').classList.add('pulse'); toast('PRESS NEXT FOR THE CREDITS ▶'); });
function extinguishAll(){
  const cs = [...candlesEl.querySelectorAll('.candle:not(.out)')];
  cs.forEach((c,i) => setTimeout(() => { c.classList.add('out'); sfx.blip(); if (i === cs.length-1) checkAllOut(); }, i*70));
}
function stopMic(){
  if (micRaf) cancelAnimationFrame(micRaf); micRaf = null;
  if (micStream){ micStream.getTracks().forEach(t => t.stop()); micStream = null; }
  if (micCtx){ micCtx.close().catch(()=>{}); micCtx = null; }
  if (musicOn && !muted) song.volume = .8;
}
$('blowBtn').addEventListener('click', async () => {
  stopMic();
  try{
    micStream = await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:false}});
    micCtx = new (window.AudioContext || window.webkitAudioContext)();
    const src = micCtx.createMediaStreamSource(micStream), an = micCtx.createAnalyser(); an.fftSize = 512; src.connect(an);
    const data = new Uint8Array(an.fftSize); let hot = 0; song.volume = .12;
    $('cakeStatus').textContent = '🎤 LISTENING… TAKE A DEEP BREATH AND BLOW!';
    const loop = () => {
      an.getByteTimeDomainData(data);
      let s = 0; for (const v of data){ const d = (v-128)/128; s += d*d; }
      hot = Math.sqrt(s/data.length) > .22 ? hot+1 : 0;
      if (hot > 7){ stopMic(); extinguishAll(); return; }
      micRaf = requestAnimationFrame(loop);
    };
    loop();
  } catch(e){ $('cakeStatus').textContent = 'MIC NOT AVAILABLE. TAP THE FLAMES INSTEAD 👆'; }
});
$('relightBtn').addEventListener('click', () => {
  stopMic(); sfx.tap(); candlesEl.querySelectorAll('.candle').forEach(c => c.classList.remove('out'));
  $('cakeStatus').textContent = candleCount + ' CANDLES LIT. MAKE A WISH!';
});

/* ---------- CREDITS ---------- */
function buildCredits(){
  const dobTxt = CFG.dob[2] + ' ' + MONTHS[CFG.dob[1]-1] + ' ' + CFG.dob[0];
  const items = [
    ['', 'A BIRTHDAY GAME', 'big'],
    ['STARRING', CFG.full_name.toUpperCase()],
    ['DIRECTED BY', CFG.from_name.toUpperCase()],
    ['SPAWNED ON', dobTxt],
    ['CURRENT LEVEL', 'LEVEL ' + turning],
    ['SPECIAL THANKS', 'EVERY LAUGH WE HAVE SHARED'],
    ['MADE WITH', '❤️ AND A LOT OF CODE'],
    ['', 'HAPPY ' + ordinal(turning).toUpperCase() + ' BIRTHDAY!<br>THE BEST IS YET TO COME ✨', 'big'],
  ];
  const c = $('credits'); c.innerHTML = '';
  items.forEach(([k,v,cls], i) => {
    const d = document.createElement('div'); d.className = 'cl'; d.style.setProperty('--i', i);
    d.innerHTML = (k ? '<div class="k"></div>' : '') + '<div class="' + (cls || 'v') + '"></div>';
    if (k) d.querySelector('.k').textContent = k;
    d.lastChild.innerHTML = v; c.appendChild(d);
  });
  setTimeout(showtime, items.length * 850 - 400);
}
$('againBtn').addEventListener('click', showtime);
$('replayBtn').addEventListener('click', () => { sfx.coin(); go_(0); });
addEventListener('pointerdown', e => { if (!e.target.closest('button,.box,#boss,.save,.candle,#boot,#levelup')) firework(e.clientX, e.clientY); }, {passive:true});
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
