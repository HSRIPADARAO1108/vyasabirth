"""
THE ANNUAL REPORT  -  A birthday website for H Vyasa Raja Rao (MBA)
--------------------------------------------------------------------
Folder layout:

    your_project/
    ├── app.py                  (this file)
    ├── requirements.txt        (streamlit + pillow)
    └── assets/
        ├── photo1.jpeg ... photo5.jpeg   (any number of photo*.jpg / .jpeg / .png / .webp)
        └── birthday_music.mp3            (keep under ~5 MB)

Run:  streamlit run app.py

His age is calculated from "dob" below: 17/12/2004 makes him 22 on 17 Dec 2026.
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
    "course": "MBA",

    "message": [
        "Another year, another milestone. Watching my brother grow into a young professional who is "
        "building his future through an MBA makes me proud in ways that are hard to put into words.",
        "The MBA teaches you to read markets, lead teams and decide under pressure. But the qualities "
        "that matter most, discipline, humility and kindness, are the ones I have seen in you for years.",
        "As you step into a new year, I wish you clarity in your decisions, courage in your risks, and "
        "returns far beyond your expectations. Whatever you build, build it with the same heart. "
        "And remember: your brother is your most loyal stakeholder.",
    ],

    "timeline": [
        {"when": "17 DEC 2004", "title": "The Beginning",
         "text": "H Vyasa Raja Rao joins the family. Best launch of the decade."},
        {"when": "PRESENT", "title": "The MBA Chapter",
         "text": "Building skills, a network and a vision for the career ahead."},
        {"when": "17 DEC 2026", "title": "Another Year Added",
         "text": "A new year, a new set of goals, and a brother cheering from the front row."},
        {"when": "NEXT", "title": "The Road Ahead",
         "text": "Bigger goals. Bigger wins. Same strong values."},
    ],

    # Growth chart: [year label, milestone, index value 0-100]. Replace with his real milestones.
    "growth": [
        ["2004", "Launch", 6],
        ["2010", "School years", 20],
        ["2016", "Teen years", 36],
        ["2022", "Graduation", 56],
        ["2026", "MBA", 76],
        ["2027", "Target", 100],
    ],

    "swot": {
        "S": ["Strong work ethic", "Family-first values", "Curiosity to keep learning"],
        "W": ["Too modest about his own wins", "Underrates how much he can do"],
        "O": ["An MBA network full of possibilities", "New industries, new roles, new paths",
              "Startups, consulting, finance: whatever he picks"],
        "T": ["Procrastination (the villain of every story)", "Skipping sleep before deadlines"],
    },

    "priorities": [
        ["HEALTH", "Sleep well, move daily, eat right. The best asset on your balance sheet is a healthy you."],
        ["CAREER", "May every internship, project and interview add real value. Aim high, stay curious, and let your work speak."],
        ["WEALTH", "May your income grow, your investments compound and your decisions stay wise. Build slowly and think long-term."],
        ["RELATIONSHIPS", "Invest in people who invest in you. Keep the circle small, strong and honest."],
        ["PEACE OF MIND", "Success feels better with a calm mind. Take breaks, enjoy small joys and never forget to smile."],
    ],

    "memos": [
        {"subject": "WHEN THE PRESSURE IS HIGH",
         "text": "Deadlines, case studies, group projects, interviews. It all feels heavy until it is done. "
                 "Take a breath, break it into small tasks and finish one at a time. You have handled every pressure so far."},
        {"subject": "WHEN A DECISION IS HARD",
         "text": "Make the best decision with the information you have, then back it with action. "
                 "No one gets every call right. Call me, and we will talk it through like partners."},
        {"subject": "WHEN YOU ACHIEVE SOMETHING BIG",
         "text": "An offer letter, a top grade, an idea that works. Celebrate properly and tell me first. "
                 "Your win is the whole family's win."},
    ],

    # Awards: [title, citation]
    "awards": [
        ["Best Brother of the Year", "Unanimous decision. There were no other nominees."],
        ["Chief Calm Officer", "For staying composed through deadlines, vivas and group projects."],
        ["Most Valuable Stakeholder", "Every family decision improves when he is in the room."],
        ["Future Leader Award", "Presented in advance, with full confidence in the outcome."],
    ],

    "captions": [
        "A memory worth keeping forever",
        "Moments that make life beautiful",
        "The smiles we will always remember",
        "Together through every chapter",
        "More memories, more adventures ahead",
    ],

    "closing": "Thank you for being the person you are. This report is only a small acknowledgment of a "
               "very large contribution to my life. Here's to the year ahead.",
}

# =========================================================
# 2. PAGE SETUP (hides Streamlit chrome, makes the app full-screen)
# =========================================================

st.set_page_config(
    page_title=f"Happy Birthday {CONFIG['first_name']} | The Annual Report",
    page_icon="🥂",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
<style>
#MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stHeader"], [data-testid="stStatusWidget"] { display: none !important; }
html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] { background: #0a1020 !important; }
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
            img.thumbnail((1200, 1200))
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
# 4. THE WEBSITE (HTML + CSS + JS)
# =========================================================

HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Great+Vibes&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{--navy:#0a1020;--navy2:#111a33;--navy3:#18234a;--ivory:#f6f0e4;--paper:#fffaf0;--ink:#1b2133;--muted:#6c7390;
  --gold:#c9a24a;--gold2:#ecd391;--line:rgba(201,162,74,.35);
  --serif:'Cormorant Garamond',Georgia,serif;--sans:'Inter',system-ui,sans-serif;--script:'Great Vibes',cursive}
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}
html,body{height:100%;overflow:hidden;background:var(--navy);color:#fff;font-family:var(--sans);font-size:16px;line-height:1.6}
button,input{font-family:inherit}
#scroller{position:fixed;inset:0;overflow-y:auto;overflow-x:hidden;-webkit-overflow-scrolling:touch;scroll-behavior:smooth}
#fx{position:fixed;inset:0;width:100%;height:100%;z-index:80;pointer-events:none}

/* sections */
.sec{position:relative;padding:92px 22px}
.sec.dark{background:var(--navy);color:#fff}
.sec.dark2{background:linear-gradient(var(--navy2),var(--navy));color:#fff}
.sec.light{background:var(--ivory);color:var(--ink)}
.in{max-width:980px;margin:0 auto}
.label{display:flex;align-items:center;gap:14px;font-size:11px;font-weight:600;letter-spacing:4px;color:var(--gold);margin-bottom:22px}
.label::after{content:"";height:1px;flex:1;background:var(--line)}
.label b{font-family:var(--serif);font-size:20px;letter-spacing:0;font-weight:600}
h2{font-family:var(--serif);font-weight:600;font-size:clamp(34px,7vw,58px);line-height:1.1;margin-bottom:14px}
h2 em{color:var(--gold);font-style:italic}
.lead{color:#aab1cf;max-width:620px;margin-bottom:38px;font-size:17px}
.light .lead{color:var(--muted)}
.rv{opacity:0;transform:translateY(30px);transition:opacity .9s ease,transform .9s ease;transition-delay:var(--d,0s)}
.rv.in-view{opacity:1;transform:none}
.btn{display:inline-flex;align-items:center;gap:8px;padding:13px 26px;border:1px solid var(--gold);background:transparent;color:var(--gold2);
  font-size:12px;font-weight:600;letter-spacing:3px;cursor:pointer;transition:all .3s}
.btn:hover{background:var(--gold);color:var(--navy)}
.btn.solid{background:var(--gold);color:var(--navy)}
.btn.solid:hover{background:var(--gold2)}
.light .btn{color:var(--navy3);border-color:var(--navy3)}
.light .btn:hover{background:var(--navy3);color:#fff}
.light .btn.solid{background:var(--navy3);color:#fff}
.row{display:flex;gap:12px;flex-wrap:wrap}

/* gate */
#gate{position:fixed;inset:0;z-index:100;display:flex;align-items:center;justify-content:center;flex-direction:column;text-align:center;padding:24px;
  background:radial-gradient(circle at 50% 40%,#1a2552,#070b18 75%);transition:opacity .4s .9s,visibility 0s 1.3s}
#gate .half{position:absolute;top:0;bottom:0;width:50%;background:#070b18;transition:transform 1.1s cubic-bezier(.7,0,.2,1);z-index:-1}
#gate .hl{left:0}#gate .hr{right:0}
#gate.open{opacity:0;visibility:hidden;background:transparent}
#gate.open .hl{transform:translateX(-101%)}#gate.open .hr{transform:translateX(101%)}
#gate.open .gcontent{opacity:0;transform:scale(1.2)}
.gcontent{transition:all .6s;display:flex;flex-direction:column;align-items:center}
.conf{font-size:10px;letter-spacing:6px;color:var(--gold);margin-bottom:26px}
.seal{width:132px;height:132px;border-radius:50%;border:none;cursor:pointer;position:relative;
  background:radial-gradient(circle at 35% 30%,#f3dc9c,#c9a24a 55%,#8a6a22);
  box-shadow:0 0 0 7px rgba(201,162,74,.18),0 0 60px rgba(201,162,74,.45),inset 0 -6px 12px rgba(0,0,0,.3);
  font-family:var(--serif);font-size:56px;font-weight:700;color:#4a3410;animation:breathe 2.4s ease-in-out infinite}
.seal::after{content:"";position:absolute;inset:-16px;border-radius:50%;border:1px solid rgba(201,162,74,.5);animation:ripple 2.4s ease-out infinite}
@keyframes breathe{50%{transform:scale(1.05)}}
@keyframes ripple{from{transform:scale(.85);opacity:1}to{transform:scale(1.4);opacity:0}}
.gtitle{font-family:var(--serif);font-size:clamp(26px,6.5vw,40px);margin:30px 0 6px}
.gsub{color:#8f97b8;font-size:12px;letter-spacing:4px}
.gtap{margin-top:28px;font-size:11px;letter-spacing:5px;color:var(--gold2);animation:fade 1.8s ease-in-out infinite}
@keyframes fade{50%{opacity:.35}}

/* top bar + menu */
#top{position:fixed;top:0;left:0;right:0;z-index:70;display:none;align-items:center;justify-content:space-between;
  padding:max(10px,env(safe-area-inset-top)) 16px 10px;transition:background .4s,box-shadow .4s}
#top.show{display:flex}
#top.solid{background:rgba(10,16,32,.88);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);box-shadow:0 1px 0 var(--line)}
.mono{font-family:var(--serif);font-size:22px;font-weight:700;color:var(--gold);letter-spacing:2px}
.tbtns{display:flex;gap:10px}
.ib{width:42px;height:42px;border-radius:50%;border:1px solid var(--line);background:rgba(10,16,32,.6);color:var(--gold2);font-size:17px;cursor:pointer;
  display:flex;align-items:center;justify-content:center}
#prog{position:fixed;top:0;left:0;height:3px;width:0;background:linear-gradient(90deg,var(--gold),var(--gold2));z-index:75}
#menu{position:fixed;inset:0;z-index:90;background:rgba(7,11,24,.97);display:none;flex-direction:column;justify-content:center;padding:30px 8vw;overflow-y:auto}
#menu.show{display:flex}
#menu a{font-family:var(--serif);font-size:clamp(22px,5vw,30px);color:#fff;padding:6px 0;cursor:pointer;display:flex;gap:16px;align-items:baseline;border-bottom:1px solid rgba(201,162,74,.15)}
#menu a span{font-family:var(--sans);font-size:11px;letter-spacing:3px;color:var(--gold)}
#menu a:hover{color:var(--gold2)}
#menuClose{position:absolute;top:max(14px,env(safe-area-inset-top));right:16px}

/* hero */
#hero{min-height:100vh;min-height:100dvh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:110px 22px 120px;overflow:hidden;
  background:radial-gradient(ellipse at 50% 35%,rgba(201,162,74,.18),transparent 55%),radial-gradient(circle at 85% 90%,#1a2a66,transparent 45%),var(--navy)}
.hero-in{position:relative;z-index:2}
.kicker{font-size:11px;letter-spacing:6px;color:var(--gold);font-weight:600}
.fy{display:inline-block;margin:16px 0 8px;padding:7px 18px;border:1px solid var(--line);font-size:11px;letter-spacing:4px;color:var(--gold2)}
.hname{font-family:var(--serif);font-weight:700;line-height:1;font-size:clamp(46px,13vw,120px);margin:14px 0 6px;
  background:linear-gradient(100deg,#fff 20%,var(--gold2) 45%,var(--gold) 55%,#fff 80%);background-size:220% auto;
  -webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;animation:shine 7s linear infinite}
@keyframes shine{to{background-position:220% center}}
.hfull{font-size:12px;letter-spacing:6px;color:#9aa3c4;margin-bottom:26px}
.hb{font-family:var(--serif);font-style:italic;font-size:clamp(24px,5.4vw,38px);color:var(--gold2)}
.hd{margin-top:14px;font-size:12px;letter-spacing:5px;color:#9aa3c4}
.cdown{margin-top:26px;font-family:var(--serif);font-size:clamp(20px,5vw,28px);min-height:36px}
.cdown small{display:block;font-family:var(--sans);font-size:10px;letter-spacing:4px;color:var(--gold);margin-bottom:4px}
.cue{position:absolute;bottom:62px;left:50%;transform:translateX(-50%);font-size:10px;letter-spacing:5px;color:var(--gold);z-index:2;animation:nudge 2s infinite}
@keyframes nudge{50%{transform:translate(-50%,8px)}}
.ticker{position:absolute;left:0;right:0;bottom:0;height:40px;overflow:hidden;border-top:1px solid var(--line);background:rgba(10,16,32,.7);z-index:2}
.tk{display:flex;width:max-content;animation:tick 38s linear infinite;height:100%;align-items:center}
.tk span{padding:0 30px;font-size:11px;letter-spacing:3px;color:#c4cae3;white-space:nowrap;font-weight:500}
.tk span i{color:#5ee08a;font-style:normal;margin:0 6px}
@keyframes tick{to{transform:translateX(-50%)}}

/* letter */
.paper{background:var(--paper);color:var(--ink);padding:clamp(28px,6vw,64px);box-shadow:0 30px 80px rgba(10,16,32,.18),0 0 0 1px rgba(201,162,74,.3);position:relative}
.paper::before{content:"";position:absolute;inset:10px;border:1px solid rgba(201,162,74,.4);pointer-events:none}
.lh{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;font-size:10px;letter-spacing:3px;color:var(--gold);font-weight:600;border-bottom:1px solid var(--line);padding-bottom:14px;margin-bottom:26px}
.salute{font-family:var(--serif);font-size:30px;font-style:italic;margin-bottom:14px}
.paper p{font-family:var(--serif);font-size:clamp(19px,3.8vw,23px);line-height:1.7;margin-bottom:18px}
.paper p:first-of-type::first-letter{font-size:3.4em;float:left;line-height:.85;padding:6px 10px 0 0;color:var(--gold);font-weight:700}
.sig{font-family:var(--script);font-size:clamp(40px,9vw,56px);color:var(--navy3);margin-top:10px;line-height:1.1}
.sigl{font-size:10px;letter-spacing:4px;color:var(--muted)}

/* KPIs */
.kpis{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;margin-bottom:24px}
@media(min-width:760px){.kpis{grid-template-columns:repeat(4,1fr)}}
.kpi{border:1px solid var(--line);background:linear-gradient(160deg,rgba(255,255,255,.05),rgba(255,255,255,.01));padding:22px 16px}
.kpi .kl{font-size:10px;letter-spacing:3px;color:var(--gold);font-weight:600}
.kpi .kv{font-family:var(--serif);font-weight:600;font-size:clamp(26px,6vw,40px);margin:8px 0 2px;word-break:break-all;line-height:1.1}
.kpi .ks{font-size:12px;color:#8f97b8}
.up{color:#5ee08a}
.dash{display:grid;gap:14px}
@media(min-width:760px){.dash{grid-template-columns:1fr 1.4fr}}
.card{border:1px solid var(--line);background:rgba(255,255,255,.03);padding:24px}
.card h3{font-size:11px;letter-spacing:4px;color:var(--gold);font-weight:600;margin-bottom:18px}
.donut{display:flex;align-items:center;gap:20px;flex-wrap:wrap;justify-content:center}
.donut svg{width:150px;height:150px;transform:rotate(-90deg);flex:none}
.donut .tr{stroke:rgba(255,255,255,.1)}
.donut .pg{stroke:var(--gold);stroke-linecap:round;transition:stroke-dashoffset 2s ease}
.dtxt b{font-family:var(--serif);font-size:38px;display:block;line-height:1}
.dtxt span{font-size:12px;color:#8f97b8}
.ms{list-style:none}
.ms li{display:flex;justify-content:space-between;gap:10px;padding:11px 0;border-bottom:1px solid rgba(255,255,255,.07);font-size:14px;align-items:center}
.ms li .st{font-size:11px;letter-spacing:2px;font-weight:600}
.ms li.done{color:#8f97b8}.ms li.done .st{color:#5ee08a}
.ms li.next .st{color:var(--gold2)}
.ms li.future,.ms li.future .st{color:#6c7390}
.mbar{height:6px;background:rgba(255,255,255,.1);margin-top:14px}
.mbar div{height:100%;background:linear-gradient(90deg,var(--gold),var(--gold2));width:0;transition:width 2s ease}
.mcap{font-size:12px;color:#8f97b8;margin-top:8px}

/* growth chart */
.chart{border:1px solid var(--line);background:rgba(255,255,255,.03);padding:22px 14px;overflow-x:auto;scrollbar-width:thin}
.chart svg{min-width:560px;width:100%;display:block}
.chart .ln{fill:none;stroke:var(--gold);stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 2.8s ease}
.chart.in-view .ln{stroke-dashoffset:0}
.chart .garea{opacity:0;transition:opacity 1.6s ease 1.6s}
.chart.in-view .garea{opacity:1}
.chart .gdot{opacity:0;transition:opacity .5s ease}
.chart.in-view .gdot{opacity:1}
.chart .gt{fill:#c4cae3;font-size:12px;text-anchor:middle}
.chart .gy{fill:var(--gold2);font-size:13px;font-weight:600;text-anchor:middle}
.chart .gv{fill:#fff;font-size:12px;text-anchor:middle}
.chart .pulse{animation:pls 1.8s ease-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes pls{from{transform:scale(1);opacity:.7}to{transform:scale(3);opacity:0}}
.gnote{font-size:12px;color:#8f97b8;margin-top:12px}

/* timeline */
.tl{position:relative;padding-left:34px}
.tl::before{content:"";position:absolute;left:8px;top:6px;bottom:6px;width:2px;background:linear-gradient(var(--gold),rgba(201,162,74,.1))}
.ti{position:relative;margin-bottom:34px}
.ti::before{content:"";position:absolute;left:-34px;top:6px;width:18px;height:18px;border-radius:50%;background:var(--ivory);border:3px solid var(--gold);box-shadow:0 0 0 5px rgba(201,162,74,.18)}
.tw{font-size:11px;letter-spacing:4px;color:var(--gold);font-weight:600}
.tt{font-family:var(--serif);font-size:clamp(26px,5.4vw,34px);font-weight:600;margin:4px 0}
.tx{color:var(--muted);max-width:560px}

/* exhibits */
.rail{display:flex;gap:20px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 22px 24px;margin:0 -22px;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.rail::-webkit-scrollbar{display:none}
.ex{flex:0 0 min(78vw,360px);scroll-snap-align:center;cursor:pointer}
.ex .fr{padding:10px;border:1px solid var(--line);background:rgba(255,255,255,.04);transition:transform .4s}
.ex:hover .fr{transform:translateY(-6px)}
.ex img,.ex .ph{width:100%;aspect-ratio:4/5;object-fit:cover;display:block;background:#1c2750}
.ex .ph{display:flex;align-items:center;justify-content:center;text-align:center;padding:16px;font-size:13px;color:#8f97b8}
.ex .en{margin-top:12px;font-size:10px;letter-spacing:4px;color:var(--gold);font-weight:600}
.ex .ec{font-family:var(--serif);font-size:21px;font-style:italic;color:#e7eaf8;margin-top:2px}
#lightbox{position:fixed;inset:0;z-index:95;background:rgba(7,11,24,.96);display:none;align-items:center;justify-content:center;padding:16px;cursor:zoom-out}
#lightbox.show{display:flex}
#lightbox img{max-width:100%;max-height:92dvh;border:1px solid var(--gold)}

/* swot */
.swot,.awards{display:grid;gap:16px}
@media(min-width:700px){.swot,.awards{grid-template-columns:1fr 1fr}}
.sw{background:var(--paper);color:var(--ink);border:1px solid rgba(201,162,74,.4);padding:26px;position:relative;overflow:hidden;transition:transform .4s,box-shadow .4s}
.sw:hover{transform:translateY(-5px);box-shadow:0 20px 40px rgba(10,16,32,.15)}
.sw .big{position:absolute;right:14px;top:-14px;font-family:var(--serif);font-size:110px;font-weight:700;color:rgba(201,162,74,.18);line-height:1}
.sw h4{font-size:11px;letter-spacing:4px;color:var(--gold);font-weight:600;margin-bottom:12px}
.sw ul{list-style:none;position:relative}
.sw li{font-family:var(--serif);font-size:20px;padding:5px 0 5px 20px;position:relative;line-height:1.3}
.sw li::before{content:"";position:absolute;left:0;top:15px;width:8px;height:8px;background:var(--gold);transform:rotate(45deg)}

/* priorities */
.tabs{display:flex;gap:8px;overflow-x:auto;margin-bottom:22px;scrollbar-width:none;padding-bottom:4px}
.tabs::-webkit-scrollbar{display:none}
.tab{flex:none;padding:11px 18px;border:1px solid var(--line);background:transparent;color:#aab1cf;font-size:11px;font-weight:600;letter-spacing:3px;cursor:pointer;transition:all .3s}
.tab.on{background:var(--gold);color:var(--navy);border-color:var(--gold)}
.pane{border:1px solid var(--line);padding:clamp(24px,5vw,44px);background:rgba(255,255,255,.03);min-height:200px}
.pane .pn{font-family:var(--serif);font-size:70px;color:rgba(201,162,74,.35);line-height:1}
.pane .pt{font-family:var(--serif);font-size:clamp(28px,6vw,40px);margin:6px 0 10px;color:var(--gold2)}
.pane .px{font-family:var(--serif);font-size:clamp(20px,4.2vw,26px);line-height:1.6;color:#e7eaf8}
.pane.swap,.vcard.show{animation:swap .5s ease}
@keyframes swap{from{opacity:0;transform:translateX(18px)}to{opacity:1;transform:none}}

/* memos */
.memo{background:var(--paper);border:1px solid rgba(201,162,74,.4);margin-bottom:14px;cursor:pointer;color:var(--ink)}
.memo .mh{display:flex;justify-content:space-between;align-items:center;gap:14px;padding:20px 22px}
.memo .mt{font-size:10px;letter-spacing:3px;color:var(--gold);font-weight:600}
.memo .ms2{font-family:var(--serif);font-size:clamp(19px,4.4vw,24px);font-weight:600;margin-top:2px}
.memo .ar{color:var(--gold);transition:transform .4s;font-size:14px}
.memo.open .ar{transform:rotate(180deg)}
.memo .mb{max-height:0;overflow:hidden;transition:max-height .6s ease}
.memo.open .mb{max-height:520px}
.memo .mbi{padding:0 22px 24px}
.memo .meta{font-size:11px;letter-spacing:2px;color:var(--muted);border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:10px 0;margin-bottom:14px;line-height:1.9}
.memo .meta b{color:var(--ink)}
.memo .mx{font-family:var(--serif);font-size:clamp(19px,4vw,22px);line-height:1.7}

/* vision card */
.vform{display:grid;gap:14px;margin-bottom:22px}
.vform label{font-size:10px;letter-spacing:3px;color:var(--gold);font-weight:600;display:block;margin-bottom:6px}
.vform input{width:100%;padding:14px 16px;background:rgba(255,255,255,.05);border:1px solid var(--line);color:#fff;font-size:16px;outline:none}
.vform input:focus{border-color:var(--gold)}
.vform input::placeholder{color:#6c7390}
.vcard{display:none;background:linear-gradient(150deg,#111a33,#0a1020);border:1px solid var(--gold);padding:clamp(24px,5vw,40px);position:relative;margin-top:8px}
.vcard.show{display:block}
.vcard::before{content:"";position:absolute;inset:8px;border:1px solid rgba(201,162,74,.3);pointer-events:none}
.vc1{font-size:10px;letter-spacing:5px;color:var(--gold);text-align:center}
.vc2{font-family:var(--serif);font-size:clamp(26px,6vw,38px);text-align:center;margin:8px 0 22px}
.vi{padding:12px 0;border-top:1px solid rgba(201,162,74,.25)}
.vi b{display:block;font-size:10px;letter-spacing:3px;color:var(--gold);margin-bottom:2px}
.vi span{font-family:var(--serif);font-size:22px;line-height:1.4}
.vsig{text-align:center;margin-top:20px;font-family:var(--script);font-size:38px;color:var(--gold2)}
.vnote{text-align:center;font-size:11px;letter-spacing:2px;color:#8f97b8;margin-top:4px}

/* awards */
.aw{display:flex;gap:18px;align-items:center;background:var(--paper);color:var(--ink);border:1px solid rgba(201,162,74,.4);padding:24px;transition:transform .4s,box-shadow .4s}
.aw:hover{transform:translateY(-4px);box-shadow:0 18px 36px rgba(10,16,32,.14)}
.medal{flex:none;width:62px;height:62px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:26px;color:#4a3410;
  background:radial-gradient(circle at 35% 30%,#f3dc9c,#c9a24a 60%,#8a6a22);box-shadow:0 0 0 4px rgba(201,162,74,.2)}
.aw h4{font-family:var(--serif);font-size:23px;line-height:1.2}
.aw p{font-size:14px;color:var(--muted);margin-top:4px}

/* candles */
.cwrap{text-align:center}
.nc{display:flex;justify-content:center;gap:clamp(8px,3vw,22px);margin:46px 0 14px}
.dg{position:relative;font-family:var(--serif);font-weight:700;font-size:clamp(130px,38vw,230px);line-height:.85;cursor:pointer;
  background:linear-gradient(180deg,#f6e3a8,#c9a24a 60%,#8a6a22);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;
  filter:drop-shadow(0 6px 16px rgba(201,162,74,.35));padding-top:8px}
.fl{position:absolute;left:50%;top:-42px;width:22px;height:40px;margin-left:-11px;border-radius:50% 50% 50% 50%/62% 62% 38% 38%;
  background:radial-gradient(circle at 50% 72%,#fffbe0,#ffc247 55%,#ff7a18);box-shadow:0 0 30px 10px rgba(255,170,60,.6);animation:fk .28s infinite alternate;
  transform-origin:50% 100%;transition:opacity .35s,transform .35s;-webkit-text-fill-color:initial}
@keyframes fk{from{transform:scale(1,1) rotate(-3deg)}to{transform:scale(.88,1.1) rotate(3deg)}}
.dg.out .fl{opacity:0;transform:scale(.1)}
.dg.out::before{content:"";position:absolute;left:50%;top:-60px;width:3px;height:46px;margin-left:-1px;background:rgba(255,255,255,.4);border-radius:3px;animation:smoke 1.8s ease-out forwards;-webkit-text-fill-color:initial}
@keyframes smoke{from{opacity:.8;transform:translateY(0)}to{opacity:0;transform:translateY(-40px) scaleX(2.5)}}
#cstatus{min-height:56px;color:#c4cae3;font-family:var(--serif);font-size:clamp(20px,4.6vw,26px);font-style:italic;margin:8px 0 18px}

/* closing */
.close{text-align:center}
.cl{font-family:var(--serif);font-size:clamp(22px,4.6vw,30px);line-height:1.6;max-width:680px;margin:0 auto 26px}
.stamp{display:inline-block;border:4px double #b3261e;color:#b3261e;padding:14px 26px;font-weight:700;letter-spacing:5px;font-size:clamp(14px,3.6vw,20px);
  transform:rotate(-7deg) scale(2.4);opacity:0;margin:14px 0 26px;text-align:center;line-height:1.6;font-family:var(--serif)}
.stamp small{display:block;font-size:.62em;letter-spacing:4px;font-family:var(--sans);font-weight:600}
.stamp.slam{animation:slam .55s cubic-bezier(.2,.9,.3,1.2) forwards}
@keyframes slam{to{transform:rotate(-7deg) scale(1);opacity:.92}}
footer{background:var(--navy);padding:34px 22px;text-align:center;font-size:10px;letter-spacing:4px;color:#6f789b}
#toast{position:fixed;left:50%;bottom:max(24px,env(safe-area-inset-bottom));transform:translate(-50%,40px);z-index:99;background:var(--navy2);
  border:1px solid var(--gold);color:var(--gold2);padding:13px 22px;max-width:90vw;text-align:center;opacity:0;transition:all .5s;pointer-events:none;font-size:14px}
#toast.show{opacity:1;transform:translate(-50%,0)}
@media(prefers-reduced-motion:reduce){*{animation-duration:.01s!important;transition-duration:.01s!important}}
</style>
</head>
<body>

<canvas id="fx"></canvas>
<audio id="song" loop preload="auto" playsinline></audio>
<div id="prog"></div>

<div id="gate">
  <div class="half hl"></div><div class="half hr"></div>
  <div class="gcontent">
    <div class="conf">CONFIDENTIAL · FOR THE RECIPIENT ONLY</div>
    <button class="seal" id="seal" aria-label="Open">V</button>
    <div class="gtitle">The Annual Report</div>
    <div class="gsub" id="gSub"></div>
    <div class="gtap">TAP THE SEAL TO OPEN</div>
  </div>
</div>

<div id="top">
  <div class="mono">HVR</div>
  <div class="tbtns">
    <button class="ib" id="muteBtn" aria-label="Music">♪</button>
    <button class="ib" id="menuBtn" aria-label="Menu">☰</button>
  </div>
</div>
<div id="menu"><button class="ib" id="menuClose" aria-label="Close">✕</button><div id="menuList"></div></div>
<div id="lightbox"><img alt="Exhibit"></div>
<div id="toast"></div>

<div id="scroller">

  <section class="sec dark" id="hero" data-title="Cover">
    <div class="hero-in">
      <div class="kicker">THE ANNUAL REPORT</div>
      <div class="fy" id="fy"></div>
      <h1 class="hname" id="hName"></h1>
      <div class="hfull" id="hFull"></div>
      <div class="hb" id="hb"></div>
      <div class="hd" id="hd"></div>
      <div class="cdown" id="cdown"></div>
    </div>
    <div class="cue">SCROLL</div>
    <div class="ticker"><div class="tk" id="tk"></div></div>
  </section>

  <section class="sec light" id="letter" data-title="Chairman's Letter">
    <div class="in">
      <div class="label rv"><b></b> THE CHAIRMAN'S LETTER</div>
      <div class="paper rv">
        <div class="lh"><span id="lhFrom"></span><span id="lhDate"></span></div>
        <div class="salute" id="salute"></div>
        <div id="lbody"></div>
        <div class="sig" id="sig"></div>
        <div class="sigl">YOUR BROTHER</div>
      </div>
    </div>
  </section>

  <section class="sec dark" id="metrics" data-title="Key Metrics">
    <div class="in">
      <div class="label rv"><b></b> KEY PERFORMANCE INDICATORS</div>
      <h2 class="rv">The Year <em>In Numbers</em></h2>
      <p class="lead rv">Every figure below is live and calculated from his date of birth.</p>
      <div class="kpis rv">
        <div class="kpi"><div class="kl">AGE (YEARS)</div><div class="kv" id="kAge">0</div><div class="ks"><span class="up">▲</span> growing every second</div></div>
        <div class="kpi"><div class="kl">DAYS OF EXPERIENCE</div><div class="kv" id="kDays">0</div><div class="ks"><span class="up">▲</span> +1 every day</div></div>
        <div class="kpi"><div class="kl">WEEKS COMPLETED</div><div class="kv" id="kWeeks">0</div><div class="ks"><span class="up">▲</span> and counting</div></div>
        <div class="kpi"><div class="kl">CURRENT PROGRAMME</div><div class="kv" id="kCourse">MBA</div><div class="ks"><span class="up">▲</span> in progress</div></div>
      </div>
      <div class="dash">
        <div class="card rv">
          <h3 id="donutTitle">PROGRESS TO NEXT BIRTHDAY</h3>
          <div class="donut">
            <svg viewBox="0 0 120 120"><circle class="tr" cx="60" cy="60" r="52" fill="none" stroke-width="9"/>
              <circle class="pg" id="pg" cx="60" cy="60" r="52" fill="none" stroke-width="9" stroke-dasharray="326.7" stroke-dashoffset="326.7"/></svg>
            <div class="dtxt"><b id="pct">0%</b><span id="pctSub"></span></div>
          </div>
        </div>
        <div class="card rv">
          <h3>DAY MILESTONES</h3>
          <ul class="ms" id="ms"></ul>
          <div class="mbar"><div id="mbar"></div></div>
          <div class="mcap" id="mcap"></div>
        </div>
      </div>
    </div>
  </section>

  <section class="sec dark2" id="growth" data-title="Performance">
    <div class="in">
      <div class="label rv"><b></b> PERFORMANCE CHART</div>
      <h2 class="rv">Brother <em>Value Index</em></h2>
      <p class="lead rv">Steady growth, no corrections, outlook strong.</p>
      <div class="chart rv" id="chart"></div>
      <p class="gnote">Source: one very proud brother. Figures are unaudited but entirely sincere.</p>
    </div>
  </section>

  <section class="sec light" id="journey" data-title="The Journey">
    <div class="in">
      <div class="label rv"><b></b> CORPORATE HISTORY</div>
      <h2 class="rv">The <em>Journey</em> So Far</h2>
      <p class="lead rv">Every great company has an origin story. This is his.</p>
      <div class="tl" id="tl"></div>
    </div>
  </section>

  <section class="sec dark" id="exhibits" data-title="Exhibits">
    <div class="in">
      <div class="label rv"><b></b> SUPPORTING EXHIBITS</div>
      <h2 class="rv">A Portfolio of <em>Memories</em></h2>
      <p class="lead rv">Swipe through. Tap any exhibit to view it full size.</p>
      <div class="rail rv" id="rail"></div>
    </div>
  </section>

  <section class="sec light" id="swot" data-title="SWOT">
    <div class="in">
      <div class="label rv"><b></b> STRATEGIC ANALYSIS</div>
      <h2 class="rv">The Brother <em>SWOT</em></h2>
      <p class="lead rv">Because no MBA birthday is complete without a framework.</p>
      <div class="swot" id="swotGrid"></div>
    </div>
  </section>

  <section class="sec dark" id="priorities" data-title="Priorities">
    <div class="in">
      <div class="label rv"><b></b> STRATEGIC PRIORITIES</div>
      <h2 class="rv">My Wishes For <em>The Year</em></h2>
      <p class="lead rv">Five pillars. Choose each one to read the wish.</p>
      <div class="tabs rv" id="tabs"></div>
      <div class="pane rv" id="pane"></div>
    </div>
  </section>

  <section class="sec light" id="memos" data-title="Memos">
    <div class="in">
      <div class="label rv"><b></b> INTERNAL MEMOS</div>
      <h2 class="rv">Open <em>When…</em></h2>
      <p class="lead rv">Short memos for the moments you may need them. Tap to open.</p>
      <div id="memoList" class="rv"></div>
    </div>
  </section>

  <section class="sec dark2" id="vision" data-title="Vision Card">
    <div class="in">
      <div class="label rv"><b></b> YOUR TURN</div>
      <h2 class="rv">Set Your <em>Vision</em></h2>
      <p class="lead rv">Write three goals for the year ahead and turn them into a commitment card.</p>
      <div class="vform rv">
        <div><label>CAREER GOAL</label><input id="v1" maxlength="90" placeholder="e.g. Land a role in a firm I admire" autocomplete="off"></div>
        <div><label>PERSONAL GOAL</label><input id="v2" maxlength="90" placeholder="e.g. Build a daily fitness habit" autocomplete="off"></div>
        <div><label>ONE THING TO LEARN</label><input id="v3" maxlength="90" placeholder="e.g. Financial modelling" autocomplete="off"></div>
      </div>
      <div class="row rv"><button class="btn solid" id="vMake">CREATE MY CARD</button><button class="btn" id="vCopy">COPY AS TEXT</button></div>
      <div class="vcard" id="vcard">
        <div class="vc1" id="vc1"></div>
        <div class="vc2" id="vc2"></div>
        <div class="vi"><b>CAREER</b><span id="o1"></span></div>
        <div class="vi"><b>PERSONAL</b><span id="o2"></span></div>
        <div class="vi"><b>LEARNING</b><span id="o3"></span></div>
        <div class="vsig" id="vsig"></div>
        <div class="vnote">TAKE A SCREENSHOT TO KEEP IT. CHECK BACK ON YOUR NEXT BIRTHDAY.</div>
      </div>
    </div>
  </section>

  <section class="sec light" id="awards" data-title="Awards">
    <div class="in">
      <div class="label rv"><b></b> BOARD RECOGNITIONS</div>
      <h2 class="rv">Awards &amp; <em>Honours</em></h2>
      <p class="lead rv">Voted by a very biased board of directors.</p>
      <div class="awards" id="awardGrid"></div>
    </div>
  </section>

  <section class="sec dark" id="toastSec" data-title="The Toast">
    <div class="in cwrap">
      <div class="label rv"><b></b> THE CELEBRATION</div>
      <h2 class="rv">Make A <em>Wish</em></h2>
      <p class="lead rv" style="margin-left:auto;margin-right:auto">Close your eyes, make a wish, then blow into your microphone. Or just tap the flames.</p>
      <div class="nc rv" id="nc"></div>
      <div id="cstatus"></div>
      <div class="row rv" style="justify-content:center">
        <button class="btn solid" id="blowBtn">🎤 BLOW OUT</button>
        <button class="btn" id="toastBtn">🥂 RAISE A TOAST</button>
        <button class="btn" id="relightBtn">RELIGHT</button>
      </div>
    </div>
  </section>

  <section class="sec light close" id="closing" data-title="Closing Remarks">
    <div class="in">
      <div class="label rv"><b></b> CLOSING REMARKS</div>
      <p class="cl rv" id="closeTxt"></p>
      <div class="stamp" id="stamp"></div>
      <div class="sig rv" id="sig2"></div>
      <div class="sigl rv">YOUR BROTHER · CHAIRMAN &amp; MOST LOYAL STAKEHOLDER</div>
      <div class="row rv" style="justify-content:center;margin-top:34px">
        <button class="btn solid" id="againBtn">🎆 CELEBRATE</button>
        <button class="btn" id="topBtn">↑ BACK TO COVER</button>
      </div>
    </div>
  </section>
  <footer id="foot"></footer>
</div>

<script>
const CFG = __CFG__;
const PHOTOS = __PHOTOS__;
const SONG = __SONG__;

const $ = id => document.getElementById(id);
const pad = n => String(n).padStart(2,'0');
const ordinal = n => { const s=['th','st','nd','rd'], v=n%100; return n+(s[(v-20)%10]||s[v]||s[0]); };
const MON = ['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'];
const MONTHS = ['January','February','March','April','May','June','July','August','September','October','November','December'];
const fmt = d => d.getDate() + ' ' + MON[d.getMonth()] + ' ' + d.getFullYear();
const scroller = $('scroller');
const GOLD = ['#c9a24a','#ecd391','#f6e3a8','#ffffff','#e0b95e'];

function toast(msg, ms = 3200){
  const t = $('toast'); t.textContent = msg; t.classList.add('show');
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
const bdText = pad(CFG.birthday_day) + ' ' + MONTHS[CFG.birthday_month-1].toUpperCase() + ' ' + bYear;
const FY = bYear + '–' + String(bYear+1).slice(2);

/* ---------- fill text ---------- */
document.title = 'Happy Birthday ' + CFG.first_name;
$('gSub').textContent = CFG.full_name.toUpperCase();
$('fy').textContent = 'FISCAL YEAR ' + FY;
$('hName').textContent = CFG.first_name.toUpperCase();
$('hFull').textContent = CFG.full_name.toUpperCase();
$('hb').textContent = 'Happy ' + ordinal(turning) + ' Birthday';
$('hd').textContent = bdText;
$('lhFrom').textContent = 'FROM THE DESK OF ' + CFG.from_name.toUpperCase();
$('lhDate').textContent = bdText;
$('salute').textContent = 'Dear ' + CFG.first_name + ',';
CFG.message.forEach(m => { const p = document.createElement('p'); p.textContent = m; $('lbody').appendChild(p); });
$('sig').textContent = CFG.from_name; $('sig2').textContent = CFG.from_name;
$('kCourse').textContent = CFG.course;
$('closeTxt').textContent = CFG.closing + ' Happy ' + ordinal(turning) + ' Birthday, ' + CFG.first_name + '.';
$('stamp').innerHTML = 'APPROVED<small>BEST BROTHER · FY ' + bYear + '</small>';
$('foot').textContent = 'PREPARED WITH PRIDE FOR ' + CFG.full_name.toUpperCase() + ' · ' + bdText;
$('vc1').textContent = 'COMMITMENT CARD · FY ' + FY;
$('vc2').textContent = CFG.full_name;
$('vsig').textContent = CFG.first_name;
$('donutTitle').textContent = 'PROGRESS TO AGE ' + turning;

/* section numbers stay in order automatically */
document.querySelectorAll('.label b').forEach((b, i) => { b.textContent = pad(i+1); });

/* ticker */
const tkItems = [CFG.first_name.toUpperCase() + ' ▲ AGE ' + turning, CFG.course + ' ▲ IN PROGRESS', 'BROTHER RATING ▲ 5.0 / 5',
  'GOOD WISHES ▲ +100%', 'FAMILY PRIDE ▲ ALL-TIME HIGH', 'OUTLOOK ▲ POSITIVE', 'RISK APPETITE ▲ HEALTHY'];
const tkHtml = tkItems.map(t => '<span>' + t.replace('▲','<i>▲</i>') + '</span>').join('');
$('tk').innerHTML = tkHtml + tkHtml;

/* ---------- confetti + fireworks ---------- */
const fx = $('fx'), fc = fx.getContext('2d');
let parts = [], running = false;
function sizeFx(){ fx.width = innerWidth; fx.height = innerHeight; }
sizeFx(); addEventListener('resize', sizeFx);
function confetti(n = 130){
  for (let i=0;i<n;i++){
    const left = i%2===0;
    parts.push({t:'c',x:left?0:fx.width,y:fx.height*.8,vx:(left?1:-1)*(Math.random()*9+3),vy:-(Math.random()*15+7),g:.28,
      w:Math.random()*7+4,h:Math.random()*4+3,rot:Math.random()*6,vr:(Math.random()-.5)*.4,c:GOLD[(Math.random()*GOLD.length)|0],life:190});
  }
  go();
}
function burst(x, y, n = 60, life = 70){
  const col = GOLD[(Math.random()*GOLD.length)|0];
  for (let i=0;i<n;i++){
    const a = Math.random()*6.28, sp = Math.random()*5+1.5;
    parts.push({t:'f',x,y,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,g:.05,r:Math.random()*2+.8,c:col,life,max:life});
  }
  go();
}
function firework(x, y){ burst(x ?? Math.random()*fx.width, y ?? Math.random()*fx.height*.5 + 60); }
function showtime(){ confetti(130); for (let i=0;i<5;i++) setTimeout(() => firework(), i*350); }
function go(){ if (!running){ running = true; requestAnimationFrame(loopFx); } }
function loopFx(){
  fc.clearRect(0,0,fx.width,fx.height);
  parts = parts.filter(p => p.life > 0 && p.y < fx.height + 30);
  for (const p of parts){
    p.life--; p.vy += p.g; p.x += p.vx; p.y += p.vy; p.vx *= .99;
    if (p.t === 'c'){ p.rot += p.vr; fc.save(); fc.translate(p.x,p.y); fc.rotate(p.rot); fc.fillStyle = p.c; fc.fillRect(-p.w/2,-p.h/2,p.w,p.h); fc.restore(); }
    else { fc.globalAlpha = Math.max(p.life/p.max,0); fc.fillStyle = p.c; fc.beginPath(); fc.arc(p.x,p.y,p.r,0,6.28); fc.fill(); fc.globalAlpha = 1; }
  }
  if (parts.length) requestAnimationFrame(loopFx); else { running = false; fc.clearRect(0,0,fx.width,fx.height); }
}
addEventListener('pointerdown', e => { if (!e.target.closest('button,input,.memo,.ex,.dg,.tab,#menu,#lightbox')) burst(e.clientX, e.clientY, 34, 45); }, {passive:true});

/* ---------- soft chimes ---------- */
let sctx = null;
function bell(f, when = 0, dur = 1.6, vol = .07){
  try{
    sctx = sctx || new (window.AudioContext || window.webkitAudioContext)();
    if (sctx.state === 'suspended') sctx.resume();
    [1, 2.01, 3.02].forEach((m, i) => {
      const o = sctx.createOscillator(), g = sctx.createGain(), t = sctx.currentTime + when;
      o.type = 'sine'; o.frequency.value = f*m; g.gain.setValueAtTime(vol/(i+1), t); g.gain.exponentialRampToValueAtTime(.0001, t + dur/(i+1));
      o.connect(g); g.connect(sctx.destination); o.start(t); o.stop(t + dur);
    });
  } catch(e){}
}

/* ---------- music + gate ---------- */
const song = $('song'), muteBtn = $('muteBtn');
let musicOn = false;
if (SONG) song.src = SONG;
song.volume = .8;
function playSong(){
  if (!SONG) return Promise.resolve();
  return song.play().then(() => { musicOn = true; muteBtn.style.opacity = 1; }).catch(() => { musicOn = false; muteBtn.style.opacity = .5; });
}
playSong();
let opened = false;
function openReport(){
  if (opened) return; opened = true;
  $('gate').classList.add('open'); playSong(); bell(523, 0); bell(784, .18); bell(1047, .36);
  $('top').classList.add('show');
  setTimeout(showtime, 700);
}
$('seal').addEventListener('click', openReport);
$('gate').addEventListener('click', openReport);
muteBtn.addEventListener('click', e => {
  e.stopPropagation();
  if (song.paused) playSong(); else { song.pause(); musicOn = false; muteBtn.style.opacity = .5; }
});
document.addEventListener('visibilitychange', () => { if (document.hidden) song.pause(); else if (musicOn) song.play().catch(()=>{}); });

/* ---------- top bar, progress, menu ---------- */
scroller.addEventListener('scroll', () => {
  const st = scroller.scrollTop, max = scroller.scrollHeight - scroller.clientHeight;
  $('prog').style.width = (max > 0 ? st/max*100 : 0) + '%';
  $('top').classList.toggle('solid', st > 60);
}, {passive:true});
[...document.querySelectorAll('section')].forEach((s, i) => {
  const a = document.createElement('a'); a.innerHTML = '<span>' + pad(i) + '</span>' + (s.dataset.title || '');
  a.addEventListener('click', () => { $('menu').classList.remove('show'); s.scrollIntoView({behavior:'smooth'}); });
  $('menuList').appendChild(a);
});
$('menuBtn').addEventListener('click', () => $('menu').classList.add('show'));
$('menuClose').addEventListener('click', () => $('menu').classList.remove('show'));

/* ---------- reveal ---------- */
const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting){
    e.target.classList.add('in-view');
    if (e.target.id === 'stamp') setTimeout(() => { e.target.classList.add('slam'); bell(196, 0, 1, .12); setTimeout(showtime, 500); }, 200);
  }
}), {root: scroller, threshold: .15});

/* ---------- live metrics ---------- */
function tick(){
  const now = new Date(), diff = now - dob;
  $('kAge').textContent = (diff / (365.2425*864e5)).toFixed(7);
  $('kDays').textContent = Math.floor(diff/864e5).toLocaleString('en-IN');
  $('kWeeks').textContent = Math.floor(diff/(7*864e5)).toLocaleString('en-IN');
  const cd = $('cdown');
  if (now < bday){
    const d = bday - now;
    cd.innerHTML = '<small>THE CELEBRATION BEGINS IN</small>' + pad(Math.floor(d/36e5)) + ' : ' + pad(Math.floor(d%36e5/6e4)) + ' : ' + pad(Math.floor(d%6e4/1e3));
  } else cd.innerHTML = '<small>TODAY</small>It is your day, ' + CFG.first_name + '.';
  const pct = now >= bday ? 100 : Math.max(0, Math.min(100, (now - prevBday)/(bday - prevBday)*100));
  $('pct').textContent = pct.toFixed(2) + '%';
  $('pg').style.strokeDashoffset = 326.7 * (1 - pct/100);
  $('pctSub').textContent = now >= bday ? 'Milestone reached 🎉' : 'of the year completed';
}
tick(); setInterval(tick, 1000);

/* day milestones (real dates from his DOB) */
(function(){
  const list = [7500, 8000, 8500, 9000, 9500, 10000];
  const days = Math.floor((new Date() - dob)/864e5);
  const nextIdx = list.findIndex(n => n > days);
  list.forEach((n, i) => {
    const li = document.createElement('li'), cls = n <= days ? 'done' : (i === nextIdx ? 'next' : 'future');
    li.className = cls; li.innerHTML = '<span></span><span class="st"></span>';
    li.children[0].textContent = n.toLocaleString('en-IN') + 'th day · ' + fmt(new Date(dob.getTime() + n*864e5));
    li.children[1].textContent = cls === 'done' ? '✓ ACHIEVED' : (cls === 'next' ? '▶ NEXT' : 'UPCOMING');
    $('ms').appendChild(li);
  });
  if (nextIdx > -1){
    const prev = nextIdx > 0 ? list[nextIdx-1] : 0, nx = list[nextIdx];
    setTimeout(() => { $('mbar').style.width = ((days - prev)/(nx - prev)*100) + '%'; }, 600);
    $('mcap').textContent = (nx - days).toLocaleString('en-IN') + ' days to the ' + nx.toLocaleString('en-IN') + 'th day';
  }
})();

/* ---------- growth chart ---------- */
(function(){
  const G = CFG.growth || [], W = 600, H = 290, pl = 40, pr = 40, pt = 46, pb = 62;
  if (G.length < 2) { $('growth').style.display = 'none'; return; }
  const pts = G.map((g, i) => [pl + i*(W-pl-pr)/(G.length-1), H-pb - g[2]/100*(H-pb-pt)]);
  const line = pts.map((p, i) => (i ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join(' ');
  const last = pts[pts.length-1], first = pts[0];
  const area = line + ' L' + last[0].toFixed(1) + ' ' + (H-pb) + ' L' + first[0].toFixed(1) + ' ' + (H-pb) + ' Z';
  let grid = '';
  for (let k = 0; k < 4; k++){ const y = pt + k*(H-pb-pt)/3; grid += '<line x1="' + pl + '" x2="' + (W-pr) + '" y1="' + y + '" y2="' + y + '" stroke="rgba(201,162,74,.14)"/>'; }
  let marks = '';
  pts.forEach((p, i) => {
    const isLast = i === pts.length-1;
    marks += '<g class="gdot" style="transition-delay:' + (0.4 + i*0.45) + 's">' +
      (isLast ? '<circle class="pulse" cx="' + p[0] + '" cy="' + p[1] + '" r="7" fill="#c9a24a"/>' : '') +
      '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="' + (isLast ? 8 : 5.5) + '" fill="#0a1020" stroke="#ecd391" stroke-width="2.5"/>' +
      '<text class="gv" x="' + p[0] + '" y="' + (p[1]-16) + '">' + G[i][2] + '</text>' +
      '<text class="gy" x="' + p[0] + '" y="' + (H-pb+22) + '">' + G[i][0] + '</text>' +
      '<text class="gt" x="' + p[0] + '" y="' + (H-pb+40) + '">' + G[i][1] + '</text></g>';
  });
  $('chart').innerHTML = '<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Brother value index over the years" font-family="Inter,system-ui,sans-serif">' +
    '<defs><linearGradient id="ga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9a24a" stop-opacity=".38"/><stop offset="1" stop-color="#c9a24a" stop-opacity="0"/></linearGradient></defs>' +
    grid + '<path class="garea" d="' + area + '" fill="url(#ga)"/><path class="ln" pathLength="1" d="' + line + '"/>' + marks + '</svg>';
})();

/* ---------- timeline ---------- */
CFG.timeline.forEach((t, i) => {
  const d = document.createElement('div'); d.className = 'ti rv'; d.style.setProperty('--d', (i*.08) + 's');
  d.innerHTML = '<div class="tw"></div><div class="tt"></div><div class="tx"></div>';
  d.children[0].textContent = t.when; d.children[1].textContent = t.title; d.children[2].textContent = t.text;
  $('tl').appendChild(d);
});

/* ---------- exhibits ---------- */
const L = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
for (let i = 0; i < Math.max(PHOTOS.length, 5); i++){
  const d = document.createElement('div'); d.className = 'ex';
  const fr = document.createElement('div'); fr.className = 'fr';
  if (PHOTOS[i]){
    const im = document.createElement('img'); im.src = PHOTOS[i]; im.alt = 'Exhibit ' + L[i]; im.loading = 'lazy'; fr.appendChild(im);
    d.addEventListener('click', () => { $('lightbox').querySelector('img').src = PHOTOS[i]; $('lightbox').classList.add('show'); });
  } else {
    const ph = document.createElement('div'); ph.className = 'ph'; ph.textContent = 'Add photo' + (i+1) + '.jpeg to the assets folder'; fr.appendChild(ph);
  }
  const en = document.createElement('div'); en.className = 'en'; en.textContent = 'EXHIBIT ' + (L[i] || (i+1));
  const ec = document.createElement('div'); ec.className = 'ec'; ec.textContent = CFG.captions[i % CFG.captions.length];
  d.append(fr, en, ec); $('rail').appendChild(d);
}
$('lightbox').addEventListener('click', () => $('lightbox').classList.remove('show'));

/* ---------- SWOT ---------- */
const swotNames = {S:'STRENGTHS', W:'WEAKNESSES', O:'OPPORTUNITIES', T:'THREATS'};
['S','W','O','T'].forEach((k, i) => {
  const d = document.createElement('div'); d.className = 'sw rv'; d.style.setProperty('--d', (i*.1) + 's');
  d.innerHTML = '<div class="big">' + k + '</div><h4>' + swotNames[k] + '</h4><ul></ul>';
  (CFG.swot[k] || []).forEach(t => { const li = document.createElement('li'); li.textContent = t; d.querySelector('ul').appendChild(li); });
  $('swotGrid').appendChild(d);
});

/* ---------- priorities ---------- */
function showPane(i){
  document.querySelectorAll('.tab').forEach((t, k) => t.classList.toggle('on', k === i));
  const p = CFG.priorities[i], pane = $('pane');
  pane.classList.remove('swap'); void pane.offsetWidth; pane.classList.add('swap');
  pane.innerHTML = '<div class="pn"></div><div class="pt"></div><div class="px"></div>';
  pane.children[0].textContent = pad(i+1); pane.children[1].textContent = p[0]; pane.children[2].textContent = p[1];
}
CFG.priorities.forEach((p, i) => {
  const b = document.createElement('button'); b.className = 'tab'; b.textContent = p[0];
  b.addEventListener('click', () => { showPane(i); bell(660 + i*60, 0, .9, .04); });
  $('tabs').appendChild(b);
});
showPane(0);

/* ---------- memos ---------- */
CFG.memos.forEach((m, i) => {
  const d = document.createElement('div'); d.className = 'memo';
  d.innerHTML = '<div class="mh"><div><div class="mt"></div><div class="ms2"></div></div><div class="ar">▼</div></div>' +
    '<div class="mb"><div class="mbi"><div class="meta"></div><div class="mx"></div></div></div>';
  d.querySelector('.mt').textContent = 'MEMO ' + pad(i+1);
  d.querySelector('.ms2').textContent = 'Re: ' + m.subject.charAt(0) + m.subject.slice(1).toLowerCase();
  const meta = d.querySelector('.meta');
  [['TO', CFG.full_name], ['FROM', CFG.from_name], ['RE', m.subject]].forEach(([k, v], j) => {
    if (j) meta.appendChild(document.createElement('br'));
    const b = document.createElement('b'); b.textContent = k + ': '; meta.append(b, v);
  });
  d.querySelector('.mx').textContent = m.text;
  d.addEventListener('click', () => {
    const was = d.classList.contains('open');
    document.querySelectorAll('.memo.open').forEach(x => x.classList.remove('open'));
    if (!was){ d.classList.add('open'); bell(880, 0, .8, .04); }
  });
  $('memoList').appendChild(d);
});

/* ---------- vision card ---------- */
const VKEY = 'vyasa_vision_v1';
function renderVision(v){ $('o1').textContent = v[0]; $('o2').textContent = v[1]; $('o3').textContent = v[2]; $('vcard').classList.add('show'); }
$('vMake').addEventListener('click', () => {
  const v = [$('v1').value.trim(), $('v2').value.trim(), $('v3').value.trim()];
  if (!v[0] && !v[1] && !v[2]){ toast('Write at least one goal first ✍️'); return; }
  const w = v.map(x => x || '—');
  renderVision(w); try{ localStorage.setItem(VKEY, JSON.stringify(w)); }catch(e){}
  bell(523,0); bell(659,.12); bell(784,.24); showtime();
  setTimeout(() => $('vcard').scrollIntoView({behavior:'smooth', block:'center'}), 300);
});
$('vCopy').addEventListener('click', async () => {
  const v = [$('o1').textContent || $('v1').value, $('o2').textContent || $('v2').value, $('o3').textContent || $('v3').value];
  const txt = CFG.full_name + ' · Commitment Card FY ' + bYear + '\nCareer: ' + v[0] + '\nPersonal: ' + v[1] + '\nLearning: ' + v[2];
  try{ await navigator.clipboard.writeText(txt); toast('Copied to clipboard ✓'); } catch(e){ toast('Copy is blocked here. Take a screenshot instead.'); }
});
try{
  const saved = JSON.parse(localStorage.getItem(VKEY) || 'null');
  if (saved && saved.length === 3){ renderVision(saved); ['v1','v2','v3'].forEach((id, i) => { $(id).value = saved[i] === '—' ? '' : saved[i]; }); }
}catch(e){}

/* ---------- awards ---------- */
(CFG.awards || []).forEach((a, i) => {
  const d = document.createElement('div'); d.className = 'aw rv'; d.style.setProperty('--d', (i*.1) + 's');
  d.innerHTML = '<div class="medal">★</div><div><h4></h4><p></p></div>';
  d.querySelector('h4').textContent = a[0]; d.querySelector('p').textContent = a[1];
  $('awardGrid').appendChild(d);
});

/* ---------- candles ---------- */
String(turning).split('').forEach(ch => {
  const d = document.createElement('div'); d.className = 'dg'; d.textContent = ch;
  const f = document.createElement('div'); f.className = 'fl'; d.appendChild(f);
  d.addEventListener('click', () => { if (!d.classList.contains('out')){ d.classList.add('out'); bell(784, 0, .6, .05); checkAllOut(); } });
  $('nc').appendChild(d);
});
$('cstatus').textContent = 'Make a wish… 🕯️';
let micStream = null, micCtx = null, micRaf = null;
function checkAllOut(){
  if (document.querySelectorAll('.dg:not(.out)').length === 0){
    stopMic(); $('cstatus').textContent = 'Wish accepted. Here is to a spectacular year ahead.';
    bell(523,0); bell(659,.15); bell(784,.3); bell(1047,.45); showtime();
  } else $('cstatus').textContent = 'One more to go…';
}
function extinguishAll(){
  const cs = [...document.querySelectorAll('.dg:not(.out)')];
  cs.forEach((c, i) => setTimeout(() => { c.classList.add('out'); if (i === cs.length-1) checkAllOut(); }, i*220));
}
function stopMic(){
  if (micRaf) cancelAnimationFrame(micRaf); micRaf = null;
  if (micStream){ micStream.getTracks().forEach(t => t.stop()); micStream = null; }
  if (micCtx){ micCtx.close().catch(()=>{}); micCtx = null; }
  if (musicOn) song.volume = .8;
}
$('blowBtn').addEventListener('click', async () => {
  stopMic();
  try{
    micStream = await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:false}});
    micCtx = new (window.AudioContext || window.webkitAudioContext)();
    const src = micCtx.createMediaStreamSource(micStream), an = micCtx.createAnalyser(); an.fftSize = 512; src.connect(an);
    const data = new Uint8Array(an.fftSize); let hot = 0; song.volume = .12;
    $('cstatus').textContent = '🎤 Listening… take a deep breath and blow!';
    const loop = () => {
      an.getByteTimeDomainData(data);
      let s = 0; for (const v of data){ const d = (v-128)/128; s += d*d; }
      hot = Math.sqrt(s/data.length) > .22 ? hot+1 : 0;
      if (hot > 7){ stopMic(); extinguishAll(); return; }
      micRaf = requestAnimationFrame(loop);
    };
    loop();
  } catch(e){ $('cstatus').textContent = 'Microphone not available here. Tap the flames instead 👆'; }
});
$('relightBtn').addEventListener('click', () => { stopMic(); document.querySelectorAll('.dg').forEach(c => c.classList.remove('out')); $('cstatus').textContent = 'Make a wish… 🕯️'; });
$('toastBtn').addEventListener('click', () => {
  bell(1568, 0, 1.2, .06); bell(2093, .08, 1.2, .05);
  for (let i=0;i<4;i++) setTimeout(() => firework(), i*180);
  toast('🥂 Cheers to you, ' + CFG.first_name + '!');
});

/* ---------- finale ---------- */
$('againBtn').addEventListener('click', showtime);
$('topBtn').addEventListener('click', () => scroller.scrollTo({top:0, behavior:'smooth'}));

document.querySelectorAll('.rv,#stamp,.chart').forEach(el => io.observe(el));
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
