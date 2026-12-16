"""
THE BIRTHDAY RETURN  -  an income-tax-return styled birthday website
for H Vyasa Raja Rao (MBA student, future CA and PhD in Accountancy)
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
All the text you see on the site comes from CONFIG, so edit it freely.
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
    "goals": ["CA", "PhD in Accountancy"],

    # Cover note (one paragraph per item)
    "message": [
        "Another year, another milestone. Watching my brother build his future through an MBA, "
        "with the dream of becoming a Chartered Accountant and a PhD scholar in Accountancy, "
        "makes me proud in ways that are hard to put into words.",
        "Accountancy is the language of business. It rewards patience, accuracy and honesty, "
        "and those are the qualities I have seen in you for years. Every ledger you balance "
        "and every standard you master will make you a professional people trust.",
        "As you step into a new year, I wish you clarity in your decisions, courage in your "
        "risks, and returns far beyond your expectations. Study hard, stay curious, and "
        "remember: your brother is your most loyal stakeholder.",
    ],

    # Schedule of income: [head, note, strength 0-100]
    "income": [
        ["Income from Discipline", "Early starts, steady revision and zero excuses.", 92],
        ["Income from Kindness", "Always the first to help and the last to complain.", 96],
        ["Income from Curiosity", "Questions that turn into skills, and skills into results.", 88],
        ["Income from Humour", "Keeps every family gathering in profit.", 80],
        ["Capital Gains on Friendship", "Long-term holdings, fully compounded, no tax due.", 90],
    ],

    # Deductions (Chapter VI-A style): [section, name, note, strength 0-100]
    "deductions": [
        ["80C", "Concentration", "Fully allowed. Distractions are not deductible.", 85],
        ["80D", "Dedication", "Allowed without limit for exam seasons.", 95],
        ["80G", "Generosity", "Donations of time and advice, always on request.", 90],
        ["80P", "Perseverance", "Claimed on every tough subject and every long study night.", 82],
    ],

    # Qualifications schedule: [stage, status, text]
    "path": [
        ["MBA", "IN PROGRESS", "Building commerce, finance and leadership skills for the road ahead."],
        ["Chartered Accountant (CA)", "TARGET", "Foundation, Intermediate, Final and articleship, one stage at a time."],
        ["PhD in Accountancy", "TARGET", "Research, teaching and ideas that move the profession forward."],
    ],

    # Balance sheet: assets, liabilities, contingent assets, contingent liabilities
    "swot": {
        "S": ["Strong work ethic", "Family-first values", "Curiosity to keep learning"],
        "W": ["Too modest about his own wins", "Underrates how much he can do"],
        "O": ["An MBA network full of possibilities", "CA and PhD pathways in finance and audit",
              "Teaching, research, consulting: whatever he picks"],
        "T": ["Procrastination (the villain of every story)", "Skipping sleep before deadlines"],
    },

    # Advance plan for the year (wishes)
    "priorities": [
        ["HEALTH", "Sleep well, move daily, eat right. The best asset on your balance sheet is a healthy you."],
        ["CAREER", "May every exam, internship and interview add real value. Aim high, stay curious, and let your work speak."],
        ["WEALTH", "May your income grow, your investments compound and your decisions stay wise. Build slowly and think long-term."],
        ["RELATIONSHIPS", "Invest in people who invest in you. Keep the circle small, strong and honest."],
        ["PEACE OF MIND", "Success feels better with a calm mind. Take breaks, enjoy small joys and never forget to smile."],
    ],

    # Notices ("Open when...")
    "memos": [
        {"subject": "WHEN THE PRESSURE IS HIGH",
         "text": "Deadlines, mock tests, case studies, interviews. It all feels heavy until it is done. "
                 "Take a breath, break it into small tasks and finish one at a time. You have handled every pressure so far."},
        {"subject": "WHEN A DECISION IS HARD",
         "text": "Make the best decision with the information you have, then back it with action. "
                 "No one gets every call right. Call me, and we will talk it through like partners."},
        {"subject": "WHEN YOU ACHIEVE SOMETHING BIG",
         "text": "A passed paper, a top grade, an idea that works. Celebrate properly and tell me first. "
                 "Your win is the whole family's win."},
    ],

    "captions": [
        "A memory worth keeping forever",
        "Moments that make life beautiful",
        "The smiles we will always remember",
        "Together through every chapter",
        "More memories, more adventures ahead",
    ],

    "closing": "Thank you for being the person you are. This return is only a small acknowledgment of a "
               "very large contribution to my life. Here's to the year ahead, and to the day I get to "
               "call you CA and Dr. Vyasa.",
}

# =========================================================
# 2. PAGE SETUP (hides Streamlit chrome, makes the app full-screen)
# =========================================================

st.set_page_config(
    page_title=f"Happy Birthday {CONFIG['first_name']} | The Birthday Return",
    page_icon="🧾",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
<style>
#MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stHeader"], [data-testid="stStatusWidget"] { display: none !important; }
html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] { background: #0f2347 !important; }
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
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&family=Caveat:wght@600;700&display=swap" rel="stylesheet">
<style>
:root{--navy:#0f2347;--navy2:#1b3a6b;--blue:#2457a6;--saffron:#e8891a;--green:#1f7a4d;--red:#b3261e;
  --bg:#e9edf4;--paper:#fff;--field:#f3f6fb;--ink:#17233b;--muted:#5d6a82;--rule:#cdd6e5;
  --sans:'IBM Plex Sans',system-ui,sans-serif;--mono:'IBM Plex Mono',ui-monospace,monospace;--hand:'Caveat',cursive}
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}
html,body{height:100%;overflow:hidden;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:16px;line-height:1.6}
button,input{font-family:inherit}
#scroller{position:fixed;inset:0;overflow-y:auto;overflow-x:hidden;-webkit-overflow-scrolling:touch;scroll-behavior:smooth}
#fx{position:fixed;inset:0;width:100%;height:100%;z-index:80;pointer-events:none}
.wrap{max-width:900px;margin:0 auto;padding:0 16px}
.sec{padding:22px 0}

/* form blocks */
.form{background:var(--paper);border:1px solid var(--rule);border-top:4px solid var(--navy)}
.fh{display:flex;align-items:center;justify-content:space-between;gap:12px;background:var(--navy);color:#fff;padding:11px 18px;font-size:13px;font-weight:600;letter-spacing:.04em}
.fh span{font-family:var(--mono);font-weight:500;font-size:12px;color:#b9c8e6}
.fb{padding:clamp(18px,4vw,34px)}
.intro{color:var(--muted);font-size:15px;max-width:640px;margin-bottom:20px}
.fields{display:grid;border:1px solid var(--rule);border-bottom:none}
@media(min-width:700px){.fields{grid-template-columns:1fr 1fr}}
.fld{display:flex;flex-direction:column;gap:2px;padding:10px 14px;border-bottom:1px solid var(--rule);background:var(--field)}
.fld:nth-child(odd){background:#fff}
.fld small{font-size:11px;font-weight:600;letter-spacing:.06em;color:var(--muted);text-transform:uppercase}
.fld b{font-family:var(--mono);font-weight:500;font-size:16px;word-break:break-word}
.btn{display:inline-flex;align-items:center;gap:8px;padding:12px 22px;border:1px solid var(--navy);background:#fff;color:var(--navy);font-size:14px;font-weight:600;cursor:pointer;transition:background .2s,color .2s}
.btn:hover{background:var(--navy);color:#fff}
.btn.solid{background:var(--saffron);border-color:var(--saffron);color:#1b1200}
.btn.solid:hover{background:#cf7610;color:#fff}
.row{display:flex;gap:10px;flex-wrap:wrap}
:focus-visible{outline:3px solid var(--saffron);outline-offset:2px}

/* gate */
#gate{position:fixed;inset:0;z-index:100;display:flex;align-items:center;justify-content:center;padding:18px;background:linear-gradient(160deg,var(--navy),#0a1730);transition:opacity .5s,visibility 0s .5s}
#gate.open{opacity:0;visibility:hidden}
.login{width:100%;max-width:430px;background:#fff;color:var(--ink);border-top:5px solid var(--saffron)}
.login .lh{background:var(--navy);color:#fff;padding:18px 22px}
.login .lh small{display:block;font-size:11px;letter-spacing:.14em;color:#b9c8e6}
.login .lh b{font-size:22px}
.login .lb{padding:22px}
.lbl{font-size:11px;font-weight:600;letter-spacing:.06em;color:var(--muted);text-transform:uppercase;margin:0 0 5px}
.pan{font-family:var(--mono);font-size:20px;letter-spacing:.12em;padding:11px 14px;background:var(--field);border:1px solid var(--rule);margin-bottom:16px}
.otp{display:flex;gap:10px;margin-bottom:18px}
.otp div{flex:1;height:54px;display:flex;align-items:center;justify-content:center;font-family:var(--mono);font-size:26px;font-weight:600;background:var(--field);border:1px solid var(--rule)}
.otp div.on{border-color:var(--green);background:#e8f5ee;color:var(--green)}
.login .btn{width:100%;justify-content:center;padding:14px}
.lnote{font-size:12px;color:var(--muted);margin-top:12px;text-align:center}

/* top bar */
#top{position:fixed;top:0;left:0;right:0;z-index:70;display:none;align-items:center;justify-content:space-between;gap:10px;background:var(--navy);color:#fff;padding:max(8px,env(safe-area-inset-top)) 16px 8px;border-bottom:3px solid var(--saffron)}
#top.show{display:flex}
.brand{font-weight:700;font-size:15px;line-height:1.2}
.brand small{display:block;font-family:var(--mono);font-weight:400;font-size:11px;color:#b9c8e6}
.tbtns{display:flex;gap:8px}
.ib{width:40px;height:40px;border:1px solid #3d5a8f;background:transparent;color:#fff;font-size:17px;cursor:pointer}
.ib:hover{background:var(--navy2)}
#prog{position:fixed;top:0;left:0;height:3px;width:0;background:var(--saffron);z-index:75}
#menu{position:fixed;inset:0;z-index:90;background:rgba(15,35,71,.97);display:none;flex-direction:column;justify-content:center;padding:30px 8vw;overflow-y:auto}
#menu.show{display:flex}
#menu a{color:#fff;font-size:clamp(17px,4vw,21px);padding:8px 0;cursor:pointer;display:flex;gap:16px;align-items:baseline;border-bottom:1px solid #2b4776}
#menu a span{font-family:var(--mono);font-size:12px;color:var(--saffron);min-width:26px}
#menu a:hover{color:#ffd9a3}
#menuClose{position:absolute;top:max(14px,env(safe-area-inset-top));right:16px}

/* cover */
#hero{min-height:100vh;min-height:100dvh;display:flex;align-items:center;justify-content:center;padding:96px 16px 40px;background:linear-gradient(160deg,var(--navy),#0a1730)}
.cov{width:100%;max-width:760px;background:#fff;color:var(--ink);border-top:5px solid var(--saffron);box-shadow:0 30px 70px rgba(0,0,0,.35)}
.cov .ct{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;padding:12px 20px;background:var(--field);border-bottom:1px solid var(--rule);font-family:var(--mono);font-size:12px;color:var(--muted)}
.cov .cb{padding:clamp(22px,5vw,44px);text-align:center}
.form-no{display:inline-block;padding:4px 14px;border:2px solid var(--navy);font-family:var(--mono);font-weight:600;font-size:14px;letter-spacing:.08em}
.cov h1{font-size:clamp(40px,11vw,76px);line-height:1.05;margin:18px 0 6px;color:var(--navy);letter-spacing:-.01em}
.sub{font-family:var(--mono);font-size:13px;color:var(--muted)}
.hb{font-size:clamp(20px,4.6vw,28px);font-weight:600;color:var(--saffron);margin:18px 0 4px}
.cdown{margin:18px auto 0;max-width:420px;border:1px solid var(--rule);background:var(--field);padding:12px}
.cdown small{display:block;font-size:11px;font-weight:600;letter-spacing:.08em;color:var(--muted)}
.cdown b{font-family:var(--mono);font-size:clamp(22px,6vw,32px);font-weight:600;color:var(--navy)}
.status{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:18px}
.chip{padding:4px 12px;font-size:12px;font-weight:600;border:1px solid var(--rule);background:#fff}
.chip.ok{background:#e8f5ee;border-color:#9bd1b3;color:var(--green)}
.chip.wait{background:#fff4e2;border-color:#f0c88b;color:#9a5a05}
.cue{margin-top:20px;font-size:12px;color:var(--muted);letter-spacing:.1em}

/* letter */
.letter p{font-size:clamp(17px,3.5vw,19px);line-height:1.8;margin-bottom:16px;max-width:680px}
.salute{font-size:20px;font-weight:600;margin-bottom:14px}
.sig{font-family:var(--hand);font-size:clamp(40px,9vw,54px);color:var(--blue);line-height:1.1;margin-top:8px}
.sigl{font-family:var(--mono);font-size:12px;color:var(--muted)}

/* KPIs */
.kpis{display:grid;grid-template-columns:repeat(2,1fr);border:1px solid var(--rule);border-bottom:none;border-right:none;margin-top:20px}
@media(min-width:760px){.kpis{grid-template-columns:repeat(4,1fr)}}
.kpi{padding:16px;border-right:1px solid var(--rule);border-bottom:1px solid var(--rule);background:var(--field)}
.kpi small{font-size:11px;font-weight:600;letter-spacing:.06em;color:var(--muted);text-transform:uppercase}
.kpi b{display:block;font-family:var(--mono);font-weight:600;font-size:clamp(19px,4.6vw,26px);color:var(--navy);word-break:break-word;line-height:1.25;margin-top:4px}
.pbar{margin-top:20px}
.pbar .lab{display:flex;justify-content:space-between;font-size:13px;color:var(--muted);margin-bottom:6px;gap:10px}
.pbar .lab b{font-family:var(--mono);color:var(--navy)}
.track{height:12px;background:var(--field);border:1px solid var(--rule)}
.track i{display:block;height:100%;width:0;background:var(--green);transition:width 1.6s ease}

/* income + deductions */
.sch{border:1px solid var(--rule)}
.sr{display:grid;grid-template-columns:1fr;gap:8px;padding:14px 16px;border-bottom:1px solid var(--rule)}
.sr:last-child{border-bottom:none}
.sr:nth-child(even){background:var(--field)}
@media(min-width:700px){.sr{grid-template-columns:1.3fr 1fr;align-items:center;gap:22px}}
.sr b{font-size:16px}
.sr .nt{font-size:14px;color:var(--muted);line-height:1.5}
.sr .sc{font-family:var(--mono);font-size:12px;color:var(--blue);font-weight:600;margin-right:8px}
.bar{height:10px;background:#dde5f2}
.bar i{display:block;height:100%;width:0;background:var(--blue);transition:width 1.6s ease}
.in-view .bar i{width:var(--w)}
.tally{margin-top:22px;border:2px solid var(--navy)}
.tl{display:flex;justify-content:space-between;gap:12px;padding:12px 16px;border-bottom:1px solid var(--rule);font-size:15px}
.tl:last-child{border-bottom:none;background:#e8f5ee;font-weight:700;color:var(--green)}
.tl span:last-child{font-family:var(--mono);font-weight:600;text-align:right}

/* qualifications */
.pt{border:1px solid var(--rule)}
.pi{display:grid;grid-template-columns:44px 1fr;gap:14px;padding:18px;border-bottom:1px solid var(--rule)}
.pi:last-child{border-bottom:none}
.pn{width:44px;height:44px;display:flex;align-items:center;justify-content:center;background:var(--navy);color:#fff;font-family:var(--mono);font-weight:600}
.pi h3{font-size:clamp(19px,4.4vw,23px);line-height:1.25}
.pi p{color:var(--muted);font-size:15px;margin-top:2px}
.tag{display:inline-block;margin-top:8px;padding:2px 10px;font-size:11px;font-weight:700;letter-spacing:.06em;border:1px solid}
.tag.now{color:var(--green);border-color:#9bd1b3;background:#e8f5ee}
.tag.target{color:#9a5a05;border-color:#f0c88b;background:#fff4e2}

/* attachments */
.rail{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:12px;scrollbar-width:thin;-webkit-overflow-scrolling:touch}
.ex{flex:0 0 min(76vw,320px);scroll-snap-align:start;cursor:pointer}
.ex .fr{padding:8px;border:1px solid var(--rule);background:#fff}
.ex img,.ex .ph{width:100%;aspect-ratio:4/5;object-fit:cover;display:block;background:var(--field)}
.ex .ph{display:flex;align-items:center;justify-content:center;text-align:center;padding:16px;font-size:13px;color:var(--muted)}
.ex .en{margin-top:8px;font-family:var(--mono);font-size:12px;font-weight:600;color:var(--blue)}
#lightbox{position:fixed;inset:0;z-index:95;background:rgba(10,23,48,.95);display:none;align-items:center;justify-content:center;padding:16px;cursor:zoom-out}
#lightbox.show{display:flex}
#lightbox img{max-width:100%;max-height:92dvh;border:3px solid #fff}

/* balance sheet */
.bs{display:grid;border:1px solid var(--rule);border-bottom:none;border-right:none}
@media(min-width:700px){.bs{grid-template-columns:1fr 1fr}}
.bc{padding:18px 20px;border-bottom:1px solid var(--rule);border-right:1px solid var(--rule)}
.bc h4{font-size:12px;font-weight:700;letter-spacing:.08em;color:var(--blue);margin-bottom:8px;display:flex;justify-content:space-between}
.bc h4 span{font-family:var(--mono);color:var(--muted);font-weight:500}
.bc ul{list-style:none}
.bc li{padding:5px 0 5px 18px;position:relative;font-size:16px;line-height:1.4}
.bc li::before{content:"";position:absolute;left:0;top:13px;width:7px;height:7px;background:var(--saffron)}

/* tabs */
.tabs{display:flex;overflow-x:auto;scrollbar-width:none;border:1px solid var(--rule);border-bottom:none}
.tabs::-webkit-scrollbar{display:none}
.tab{flex:none;padding:12px 18px;border:none;border-right:1px solid var(--rule);background:var(--field);color:var(--muted);font-size:13px;font-weight:600;letter-spacing:.04em;cursor:pointer}
.tab.on{background:var(--navy);color:#fff}
.pane{border:1px solid var(--rule);padding:clamp(20px,4vw,34px);min-height:180px}
.pane .n{font-family:var(--mono);font-size:13px;color:var(--saffron);font-weight:600}
.pane h3{font-size:clamp(24px,5.4vw,32px);margin:4px 0 8px;color:var(--navy)}
.pane p{font-size:clamp(17px,3.6vw,20px);line-height:1.7}
.pane.swap,.vcard.show{animation:swap .4s ease}
@keyframes swap{from{opacity:0;transform:translateX(14px)}to{opacity:1;transform:none}}

/* notices */
.memo{border:1px solid var(--rule);margin-bottom:10px;cursor:pointer;background:#fff}
.memo .mh{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:14px 18px;background:var(--field)}
.memo .mt{font-family:var(--mono);font-size:12px;color:var(--red);font-weight:600}
.memo .ms2{font-weight:600;font-size:17px}
.memo .ar{color:var(--blue);transition:transform .3s}
.memo.open .ar{transform:rotate(180deg)}
.memo .mb{max-height:0;overflow:hidden;transition:max-height .5s ease}
.memo.open .mb{max-height:520px}
.memo .mbi{padding:16px 18px 20px}
.memo .meta{font-family:var(--mono);font-size:12px;color:var(--muted);border-bottom:1px solid var(--rule);padding-bottom:10px;margin-bottom:12px;line-height:1.9}
.memo .meta b{color:var(--ink)}
.memo .mx{font-size:clamp(16px,3.6vw,18px);line-height:1.75}

/* acknowledgement */
.vform{display:grid;gap:14px;margin-bottom:18px}
.vform input{width:100%;padding:13px 14px;background:var(--field);border:1px solid var(--rule);color:var(--ink);font-size:16px}
.vform input:focus{border-color:var(--blue);outline:none}
.vcard{display:none;margin-top:20px;border:2px dashed var(--navy);padding:clamp(18px,4vw,30px);background:#fcfdff}
.vcard.show{display:block}
.vc1{font-family:var(--mono);font-size:12px;letter-spacing:.1em;color:var(--muted);text-align:center}
.vc2{font-size:clamp(20px,5vw,28px);font-weight:700;text-align:center;color:var(--navy);margin:4px 0 14px}
.vi{padding:10px 0;border-top:1px solid var(--rule)}
.vi small{display:block;font-size:11px;font-weight:600;letter-spacing:.06em;color:var(--muted)}
.vi span{font-size:18px}
.vack{font-family:var(--mono);font-size:13px;margin-top:12px;text-align:center;color:var(--green);font-weight:600}
.vsig{text-align:center;font-family:var(--hand);font-size:38px;color:var(--blue);margin-top:6px}

/* e-verify candles */
.cwrap{text-align:center}
.cwrap .intro{margin-left:auto;margin-right:auto}
.nc{display:flex;justify-content:center;gap:clamp(8px,3vw,22px);margin:46px 0 10px}
.dg{position:relative;font-family:var(--mono);font-weight:600;font-size:clamp(110px,34vw,200px);line-height:.9;cursor:pointer;color:var(--navy);padding-top:6px}
.fl{position:absolute;left:50%;top:-40px;width:22px;height:40px;margin-left:-11px;border-radius:50% 50% 50% 50%/62% 62% 38% 38%;
  background:radial-gradient(circle at 50% 72%,#fffbe0,#ffc247 55%,#ff7a18);box-shadow:0 0 26px 8px rgba(255,170,60,.55);animation:fk .28s infinite alternate;transform-origin:50% 100%;transition:opacity .35s,transform .35s}
@keyframes fk{from{transform:scale(1,1) rotate(-3deg)}to{transform:scale(.88,1.1) rotate(3deg)}}
.dg.out .fl{opacity:0;transform:scale(.1)}
.dg.out::before{content:"";position:absolute;left:50%;top:-58px;width:3px;height:46px;margin-left:-1px;background:rgba(23,35,59,.35);border-radius:3px;animation:smoke 1.8s ease-out forwards}
@keyframes smoke{from{opacity:.8;transform:translateY(0)}to{opacity:0;transform:translateY(-40px) scaleX(2.5)}}
#cstatus{min-height:54px;color:var(--muted);font-size:clamp(17px,4vw,21px);margin:8px 0 16px}

/* verification */
.decl{font-size:clamp(17px,3.6vw,20px);line-height:1.8;max-width:700px;margin-bottom:20px}
.vgrid{display:grid;border:1px solid var(--rule);border-bottom:none;margin-bottom:22px}
@media(min-width:700px){.vgrid{grid-template-columns:1fr 1fr}}
.stampbox{text-align:center;padding:8px 0 4px}
.stamp{display:inline-block;border:4px double var(--green);color:var(--green);padding:12px 26px;font-weight:700;letter-spacing:.14em;font-size:clamp(15px,3.8vw,22px);
  transform:rotate(-6deg) scale(2.2);opacity:0;line-height:1.5;text-align:center}
.stamp small{display:block;font-family:var(--mono);font-size:.6em;letter-spacing:.08em;font-weight:600}
.stamp.slam{animation:slam .5s cubic-bezier(.2,.9,.3,1.2) forwards}
@keyframes slam{to{transform:rotate(-6deg) scale(1);opacity:.95}}
footer{background:var(--navy);color:#9fb2d6;padding:28px 16px;margin-top:22px;text-align:center;font-family:var(--mono);font-size:11px;letter-spacing:.06em}
#toast{position:fixed;left:50%;bottom:max(24px,env(safe-area-inset-bottom));transform:translate(-50%,40px);z-index:99;background:var(--navy);border:1px solid var(--saffron);color:#fff;padding:12px 20px;max-width:90vw;text-align:center;opacity:0;transition:all .4s;pointer-events:none;font-size:14px}
#toast.show{opacity:1;transform:translate(-50%,0)}
@media(prefers-reduced-motion:reduce){*{animation-duration:.01s!important;transition-duration:.01s!important}}
</style>
</head>
<body>

<canvas id="fx"></canvas>
<audio id="song" loop preload="auto" playsinline></audio>
<div id="prog"></div>

<!-- LOGIN GATE -->
<div id="gate">
  <div class="login">
    <div class="lh"><small>BIRTHDAY RETURN FILING PORTAL</small><b>Secure e-Filing Login</b></div>
    <div class="lb">
      <div class="lbl">User ID (PAN)</div><div class="pan" id="pan"></div>
      <div class="lbl">One-time password</div>
      <div class="otp" id="otp"><div></div><div></div><div></div><div></div></div>
      <button class="btn solid" id="seal">SEND OTP &amp; E-VERIFY</button>
      <div class="lnote" id="lnote">Your return for the year is ready to be opened.</div>
    </div>
  </div>
</div>

<div id="top">
  <div class="brand">Birthday Return Portal<small id="ayTop"></small></div>
  <div class="tbtns">
    <button class="ib" id="muteBtn" aria-label="Music">♪</button>
    <button class="ib" id="menuBtn" aria-label="Menu">☰</button>
  </div>
</div>
<div id="menu"><button class="ib" id="menuClose" aria-label="Close">✕</button><div id="menuList"></div></div>
<div id="lightbox"><img alt="Attachment"></div>
<div id="toast"></div>

<div id="scroller">

  <!-- COVER -->
  <section id="hero" data-title="Cover Page">
    <div class="cov">
      <div class="ct"><span id="cAy"></span><span id="cAck"></span></div>
      <div class="cb">
        <div class="form-no">FORM ITR-B · BIRTHDAY RETURN</div>
        <h1 id="hName"></h1>
        <div class="sub" id="hFull"></div>
        <div class="hb" id="hb"></div>
        <div class="sub" id="hd"></div>
        <div class="cdown"><small>DUE DATE FOR FILING IN</small><b id="cdown"></b></div>
        <div class="status"><span class="chip ok">✓ DETAILS VERIFIED</span><span class="chip ok">✓ ZERO TAX DUE</span><span class="chip wait">● AWAITING E-VERIFICATION</span></div>
        <div class="cue">SCROLL TO REVIEW THE RETURN ↓</div>
      </div>
    </div>
  </section>

  <div class="wrap">

  <section class="sec" data-title="Part A · General Information">
    <div class="form">
      <div class="fh">PART A · GENERAL INFORMATION<span>Page 1</span></div>
      <div class="fb">
        <div class="fields" id="fields"></div>
        <div class="kpis">
          <div class="kpi"><small>Age (years)</small><b id="kAge">0</b></div>
          <div class="kpi"><small>Days completed</small><b id="kDays">0</b></div>
          <div class="kpi"><small>Weeks completed</small><b id="kWeeks">0</b></div>
          <div class="kpi"><small>Career objective</small><b id="kGoal"></b></div>
        </div>
        <div class="pbar"><div class="lab"><span>Progress to the next birthday</span><b id="pct">0%</b></div><div class="track"><i id="pbar"></i></div></div>
      </div>
    </div>
  </section>

  <section class="sec" data-title="Cover Note">
    <div class="form">
      <div class="fh">COVER NOTE FROM THE FILER<span id="lhDate"></span></div>
      <div class="fb letter">
        <div class="salute" id="salute"></div>
        <div id="lbody"></div>
        <div class="sig" id="sig"></div>
        <div class="sigl" id="sigl"></div>
      </div>
    </div>
  </section>

  <section class="sec" data-title="Schedule I · Income" id="incSec">
    <div class="form">
      <div class="fh">SCHEDULE I · INCOME FROM ALL SOURCES<span>Figures in blessings</span></div>
      <div class="fb">
        <p class="intro">Every source of income below is fully taxable in gratitude and already reported by his family.</p>
        <div class="sch" id="incList"></div>
      </div>
    </div>
  </section>

  <section class="sec" data-title="Chapter VI-A · Deductions" id="dedSec">
    <div class="form">
      <div class="fh">CHAPTER VI-A · DEDUCTIONS &amp; COMPUTATION<span>Claimed in full</span></div>
      <div class="fb">
        <p class="intro">The qualities that reduce his stress and keep his taxable worries at zero.</p>
        <div class="sch" id="dedList"></div>
        <div class="tally">
          <div class="tl"><span>Total income (all sources)</span><span>Beyond measure</span></div>
          <div class="tl"><span>Total deductions</span><span>Fully allowed</span></div>
          <div class="tl"><span>Tax payable on stress</span><span>₹ 0</span></div>
          <div class="tl"><span>Refund due: happiness</span><span>UNLIMITED</span></div>
        </div>
      </div>
    </div>
  </section>

  <section class="sec" data-title="Schedule Q · Qualifications">
    <div class="form">
      <div class="fh">SCHEDULE Q · QUALIFICATIONS &amp; FUTURE ASSETS<span>Capital in progress</span></div>
      <div class="fb">
        <p class="intro">Education is the one asset that never depreciates. Here is the plan for building it.</p>
        <div class="pt" id="path"></div>
      </div>
    </div>
  </section>

  <section class="sec" data-title="Attachments">
    <div class="form">
      <div class="fh">ATTACHMENTS · SUPPORTING DOCUMENTS<span>Tap to enlarge</span></div>
      <div class="fb">
        <p class="intro">Photographs filed as evidence of a very good year. Swipe to view them all.</p>
        <div class="rail" id="rail"></div>
      </div>
    </div>
  </section>

  <section class="sec" data-title="Schedule AL · Balance Sheet">
    <div class="form">
      <div class="fh">SCHEDULE AL · ASSETS &amp; LIABILITIES<span>As on birthday</span></div>
      <div class="fb">
        <p class="intro">An honest balance sheet, because no accountant skips the audit.</p>
        <div class="bs" id="bs"></div>
      </div>
    </div>
  </section>

  <section class="sec" data-title="Advance Plan">
    <div class="form">
      <div class="fh">ADVANCE PLAN FOR THE YEAR<span>My wishes</span></div>
      <div class="fb">
        <p class="intro">Five targets for the year ahead. Choose each one to read the wish.</p>
        <div class="tabs" id="tabs"></div>
        <div class="pane" id="pane"></div>
      </div>
    </div>
  </section>

  <section class="sec" data-title="Notices">
    <div class="form">
      <div class="fh">NOTICES &amp; COMMUNICATIONS<span>Open when…</span></div>
      <div class="fb">
        <p class="intro">Short notices for the moments you may need them. Tap a notice to open it.</p>
        <div id="memoList"></div>
      </div>
    </div>
  </section>

  <section class="sec" data-title="Your Declaration">
    <div class="form">
      <div class="fh">YOUR DECLARATION · SET THE YEAR'S TARGETS<span>Your turn</span></div>
      <div class="fb">
        <p class="intro">Write three goals for the year and generate your own acknowledgement receipt.</p>
        <div class="vform">
          <div><div class="lbl">Exam or career goal</div><input id="v1" maxlength="90" placeholder="e.g. Clear my next CA level on the first attempt" autocomplete="off"></div>
          <div><div class="lbl">Personal goal</div><input id="v2" maxlength="90" placeholder="e.g. Build a daily fitness habit" autocomplete="off"></div>
          <div><div class="lbl">One thing to learn</div><input id="v3" maxlength="90" placeholder="e.g. Financial reporting standards" autocomplete="off"></div>
        </div>
        <div class="row"><button class="btn solid" id="vMake">GENERATE RECEIPT</button><button class="btn" id="vCopy">COPY AS TEXT</button></div>
        <div class="vcard" id="vcard">
          <div class="vc1" id="vc1"></div>
          <div class="vc2" id="vc2"></div>
          <div class="vi"><small>EXAM / CAREER GOAL</small><span id="o1"></span></div>
          <div class="vi"><small>PERSONAL GOAL</small><span id="o2"></span></div>
          <div class="vi"><small>TO LEARN</small><span id="o3"></span></div>
          <div class="vack" id="vack"></div>
          <div class="vsig" id="vsig"></div>
        </div>
      </div>
    </div>
  </section>

  <section class="sec" data-title="e-Verification">
    <div class="form">
      <div class="fh">E-VERIFICATION · MAKE A WISH<span>Final step</span></div>
      <div class="fb cwrap">
        <p class="intro">Close your eyes, make a wish, then blow into your microphone to e-verify. Or just tap the flames.</p>
        <div class="nc" id="nc"></div>
        <div id="cstatus"></div>
        <div class="row" style="justify-content:center">
          <button class="btn solid" id="blowBtn">🎤 BLOW OUT</button>
          <button class="btn" id="toastBtn">🥂 RAISE A TOAST</button>
          <button class="btn" id="relightBtn">RELIGHT</button>
        </div>
      </div>
    </div>
  </section>

  <section class="sec" data-title="Verification">
    <div class="form">
      <div class="fh">VERIFICATION<span>Return filed</span></div>
      <div class="fb">
        <p class="decl" id="decl"></p>
        <div class="vgrid" id="vgrid"></div>
        <div class="stampbox"><div class="stamp" id="stamp"></div></div>
        <div class="sig" id="sig2"></div>
        <div class="sigl" id="sigl2"></div>
        <div class="row" style="margin-top:24px">
          <button class="btn solid" id="againBtn">🎆 CELEBRATE</button>
          <button class="btn" id="topBtn">↑ BACK TO COVER</button>
        </div>
      </div>
    </div>
  </section>

  </div>
  <footer id="foot"></footer>
</div>

<script>
const CFG = __CFG__;
const PHOTOS = __PHOTOS__;
const SONG = __SONG__;

const $ = id => document.getElementById(id);
const pad = n => String(n).padStart(2,'0');
const ordinal = n => { const s=['th','st','nd','rd'], v=n%100; return n+(s[(v-20)%10]||s[v]||s[0]); };
const MONTHS = ['January','February','March','April','May','June','July','August','September','October','November','December'];
const scroller = $('scroller');
const COL = ['#e8891a','#1f7a4d','#2457a6','#ffffff','#f3c16b'];
const el = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };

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
const bdText = pad(CFG.birthday_day) + ' ' + MONTHS[CFG.birthday_month-1] + ' ' + bYear;
const FY = bYear + '-' + pad((bYear+1)%100), AY = (bYear+1) + '-' + pad((bYear+2)%100);
const goalsText = CFG.goals.join(' + ');
const pan = CFG.full_name.replace(/[^A-Za-z]/g,'').toUpperCase().slice(0,5) + pad(CFG.birthday_day) + pad(CFG.birthday_month) + 'X';
const ack = 'ITRB' + bYear + pad(CFG.birthday_month) + pad(CFG.birthday_day) + '0001';

/* ---------- fill text ---------- */
document.title = 'Happy Birthday ' + CFG.first_name;
$('pan').textContent = pan;
$('ayTop').textContent = 'AY ' + AY + ' · FY ' + FY;
$('cAy').textContent = 'ASSESSMENT YEAR ' + AY;
$('cAck').textContent = 'RETURN NO. ' + ack;
$('hName').textContent = CFG.first_name;
$('hFull').textContent = CFG.full_name.toUpperCase();
$('hb').textContent = 'Happy ' + ordinal(turning) + ' Birthday';
$('hd').textContent = 'PREVIOUS YEAR ' + FY + ' · DUE ' + bdText.toUpperCase();
$('lhDate').textContent = bdText;
$('salute').textContent = 'Dear ' + CFG.first_name + ',';
CFG.message.forEach(m => $('lbody').appendChild(el('p', '', m)));
$('sig').textContent = CFG.from_name; $('sig2').textContent = CFG.from_name;
$('sigl').textContent = 'FILED BY: ' + CFG.from_name.toUpperCase() + ' (BROTHER)';
$('sigl2').textContent = 'SIGNATURE OF THE FILER · CHAIRMAN & MOST LOYAL STAKEHOLDER';
$('kGoal').textContent = goalsText;
$('decl').textContent = 'I, ' + CFG.from_name + ', solemnly declare that the love, pride and good wishes stated in this return are correct and complete, and that my brother ' + CFG.full_name + ' is the finest asset I have ever held. ' + CFG.closing;
$('foot').textContent = 'PREPARED WITH PRIDE FOR ' + CFG.full_name.toUpperCase() + ' · AY ' + AY + ' · ' + bdText.toUpperCase();
$('vc1').textContent = 'ACKNOWLEDGEMENT RECEIPT · AY ' + AY;
$('vc2').textContent = CFG.full_name;
$('vsig').textContent = CFG.first_name;
$('stamp').innerHTML = 'RETURN FILED<small>REFUND ISSUED · AY ' + AY + '</small>';

function fieldBox(k, v){ const d = el('div', 'fld'); d.append(el('small', '', k), el('b', '', v)); return d; }
[['Name of assessee', CFG.full_name], ['Date of birth', pad(CFG.dob[2]) + ' ' + MONTHS[CFG.dob[1]-1] + ' ' + CFG.dob[0]],
 ['Age on filing date', turning + ' years'], ['Status', 'Student · ' + CFG.course],
 ['Career objective', goalsText], ['Assessment year', AY], ['Return type', 'Birthday return (original)'],
 ['Filed by', CFG.from_name + ' (brother)']].forEach(([k, v]) => $('fields').appendChild(fieldBox(k, v)));
[['Filer', CFG.from_name], ['Assessee', CFG.full_name], ['Place', 'At home, with family'], ['Date', bdText],
 ['Acknowledgement no.', ack], ['Refund status', 'Issued in happiness']].forEach(([k, v]) => $('vgrid').appendChild(fieldBox(k, v)));

/* ---------- confetti + fireworks ---------- */
const fx = $('fx'), fc = fx.getContext('2d');
let parts = [], running = false;
function sizeFx(){ fx.width = innerWidth; fx.height = innerHeight; }
sizeFx(); addEventListener('resize', sizeFx);
function confetti(n = 130){
  for (let i=0;i<n;i++){
    const left = i%2===0;
    parts.push({t:'c',x:left?0:fx.width,y:fx.height*.8,vx:(left?1:-1)*(Math.random()*9+3),vy:-(Math.random()*15+7),g:.28,
      w:Math.random()*7+4,h:Math.random()*4+3,rot:Math.random()*6,vr:(Math.random()-.5)*.4,c:COL[(Math.random()*COL.length)|0],life:190});
  }
  go();
}
function burst(x, y, n = 60, life = 70){
  const col = COL[(Math.random()*COL.length)|0];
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
addEventListener('pointerdown', e => { if (!e.target.closest('button,input,.memo,.ex,.dg,.tab,#menu,#lightbox,#gate')) burst(e.clientX, e.clientY, 34, 45); }, {passive:true});

/* ---------- soft chimes ---------- */
let sctx = null;
function bell(f, when = 0, dur = 1.4, vol = .07){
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

/* ---------- music + login gate ---------- */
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
$('seal').addEventListener('click', () => {
  if (opened) return; opened = true;
  playSong(); bell(660, 0, .5, .05);
  const otp = $('otp').children, code = pad(CFG.birthday_day) + pad(CFG.birthday_month);
  $('lnote').textContent = 'Sending OTP…';
  for (let i = 0; i < 4; i++) setTimeout(() => { otp[i].textContent = code[i]; otp[i].classList.add('on'); bell(523 + i*80, 0, .4, .04); }, 400 + i*320);
  setTimeout(() => { $('lnote').textContent = '✓ Verified. Opening your return…'; }, 1800);
  setTimeout(() => {
    $('gate').classList.add('open'); $('top').classList.add('show');
    bell(523, 0); bell(784, .18); bell(1047, .36); setTimeout(showtime, 400);
  }, 2400);
});
muteBtn.addEventListener('click', () => {
  if (song.paused) playSong(); else { song.pause(); musicOn = false; muteBtn.style.opacity = .5; }
});
document.addEventListener('visibilitychange', () => { if (document.hidden) song.pause(); else if (musicOn) song.play().catch(()=>{}); });

/* ---------- progress + menu ---------- */
scroller.addEventListener('scroll', () => {
  const max = scroller.scrollHeight - scroller.clientHeight;
  $('prog').style.width = (max > 0 ? scroller.scrollTop/max*100 : 0) + '%';
}, {passive:true});
[...document.querySelectorAll('[data-title]')].forEach((s, i) => {
  const a = el('a'); a.append(el('span', '', pad(i)), s.dataset.title);
  a.addEventListener('click', () => { $('menu').classList.remove('show'); s.scrollIntoView({behavior:'smooth'}); });
  $('menuList').appendChild(a);
});
$('menuBtn').addEventListener('click', () => $('menu').classList.add('show'));
$('menuClose').addEventListener('click', () => $('menu').classList.remove('show'));

/* ---------- live metrics ---------- */
function tick(){
  const now = new Date(), diff = now - dob;
  $('kAge').textContent = (diff / (365.2425*864e5)).toFixed(7);
  $('kDays').textContent = Math.floor(diff/864e5).toLocaleString('en-IN');
  $('kWeeks').textContent = Math.floor(diff/(7*864e5)).toLocaleString('en-IN');
  if (now < bday){
    const d = bday - now;
    $('cdown').textContent = pad(Math.floor(d/36e5)) + ' : ' + pad(Math.floor(d%36e5/6e4)) + ' : ' + pad(Math.floor(d%6e4/1e3));
  } else $('cdown').textContent = 'TODAY IS THE DAY';
  const pct = now >= bday ? 100 : Math.max(0, Math.min(100, (now - prevBday)/(bday - prevBday)*100));
  $('pct').textContent = pct.toFixed(2) + '%';
  $('pbar').style.width = pct + '%';
}
tick(); setInterval(tick, 1000);

/* ---------- income + deductions ---------- */
function schRow(listId, head, note, pct, code){
  const d = el('div', 'sr'), l = el('div'), h = el('b'), bw = el('div', 'bar'), bi = el('i');
  if (code) h.appendChild(el('span', 'sc', 'SEC ' + code));
  h.append(head); l.append(h, el('div', 'nt', note));
  bi.style.setProperty('--w', pct + '%'); bw.appendChild(bi); d.append(l, bw); $(listId).appendChild(d);
}
CFG.income.forEach(r => schRow('incList', r[0], r[1], r[2]));
CFG.deductions.forEach(r => schRow('dedList', r[1], r[2], r[3], r[0]));

/* ---------- qualifications ---------- */
CFG.path.forEach((p, i) => {
  const d = el('div', 'pi'), r = el('div');
  r.append(el('h3', '', p[0]), el('p', '', p[2]), el('span', 'tag ' + (p[1].indexOf('TARGET') > -1 ? 'target' : 'now'), p[1]));
  d.append(el('div', 'pn', pad(i+1)), r); $('path').appendChild(d);
});

/* ---------- attachments ---------- */
const L = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
for (let i = 0; i < Math.max(PHOTOS.length, 5); i++){
  const d = el('div', 'ex'), fr = el('div', 'fr');
  if (PHOTOS[i]){
    const im = el('img'); im.src = PHOTOS[i]; im.alt = 'Annexure ' + L[i]; im.loading = 'lazy'; fr.appendChild(im);
    d.addEventListener('click', () => { $('lightbox').querySelector('img').src = PHOTOS[i]; $('lightbox').classList.add('show'); });
  } else fr.appendChild(el('div', 'ph', 'Add photo' + (i+1) + '.jpeg to the assets folder'));
  d.append(fr, el('div', 'en', 'ANNEXURE ' + (L[i] || (i+1))), el('div', '', CFG.captions[i % CFG.captions.length]));
  $('rail').appendChild(d);
}
$('lightbox').addEventListener('click', () => $('lightbox').classList.remove('show'));

/* ---------- balance sheet ---------- */
[['S','ASSETS','Dr'],['W','LIABILITIES','Cr'],['O','CONTINGENT ASSETS','Dr'],['T','CONTINGENT LIABILITIES','Cr']].forEach(([k, name, side]) => {
  const d = el('div', 'bc'), h = el('h4', '', name), u = el('ul');
  h.appendChild(el('span', '', side));
  (CFG.swot[k] || []).forEach(t => u.appendChild(el('li', '', t)));
  d.append(h, u); $('bs').appendChild(d);
});

/* ---------- advance plan ---------- */
function showPane(i){
  document.querySelectorAll('.tab').forEach((t, k) => t.classList.toggle('on', k === i));
  const p = CFG.priorities[i], pane = $('pane');
  pane.classList.remove('swap'); void pane.offsetWidth; pane.classList.add('swap');
  pane.replaceChildren(el('div', 'n', 'TARGET ' + pad(i+1)), el('h3', '', p[0]), el('p', '', p[1]));
}
CFG.priorities.forEach((p, i) => {
  const b = el('button', 'tab', p[0]);
  b.addEventListener('click', () => { showPane(i); bell(660 + i*60, 0, .8, .04); });
  $('tabs').appendChild(b);
});
showPane(0);

/* ---------- notices ---------- */
CFG.memos.forEach((m, i) => {
  const d = el('div', 'memo'), mh = el('div', 'mh'), t = el('div'), body = el('div', 'mb'), inner = el('div', 'mbi'), meta = el('div', 'meta');
  t.append(el('div', 'mt', 'NOTICE ' + pad(i+1)), el('div', 'ms2', 'Re: ' + m.subject.charAt(0) + m.subject.slice(1).toLowerCase()));
  mh.append(t, el('div', 'ar', '▼'));
  [['TO', CFG.full_name], ['FROM', CFG.from_name], ['SUBJECT', m.subject]].forEach(([k, v], j) => {
    if (j) meta.appendChild(el('br')); meta.append(el('b', '', k + ': '), v);
  });
  inner.append(meta, el('div', 'mx', m.text)); body.appendChild(inner); d.append(mh, body);
  d.addEventListener('click', () => {
    const was = d.classList.contains('open');
    document.querySelectorAll('.memo.open').forEach(x => x.classList.remove('open'));
    if (!was){ d.classList.add('open'); bell(880, 0, .7, .04); }
  });
  $('memoList').appendChild(d);
});

/* ---------- declaration / receipt ---------- */
const VKEY = 'vyasa_declaration_v2';
function renderVision(v){
  $('o1').textContent = v[0]; $('o2').textContent = v[1]; $('o3').textContent = v[2];
  $('vack').textContent = 'ACK NO. ' + ack + ' · FILED ' + new Date().toLocaleDateString('en-IN');
  $('vcard').classList.add('show');
}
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
  const txt = CFG.full_name + ' · Acknowledgement AY ' + AY + '\nGoal: ' + v[0] + '\nPersonal: ' + v[1] + '\nLearn: ' + v[2];
  try{ await navigator.clipboard.writeText(txt); toast('Copied to clipboard ✓'); } catch(e){ toast('Copy is blocked here. Take a screenshot instead.'); }
});
try{
  const saved = JSON.parse(localStorage.getItem(VKEY) || 'null');
  if (saved && saved.length === 3){ renderVision(saved); ['v1','v2','v3'].forEach((id, i) => { $(id).value = saved[i] === '—' ? '' : saved[i]; }); }
}catch(e){}

/* ---------- e-verify candles ---------- */
String(turning).split('').forEach(ch => {
  const d = el('div', 'dg', ch); d.appendChild(el('div', 'fl'));
  d.addEventListener('click', () => { if (!d.classList.contains('out')){ d.classList.add('out'); bell(784, 0, .6, .05); checkAllOut(); } });
  $('nc').appendChild(d);
});
$('cstatus').textContent = 'Make a wish… 🕯️';
let micStream = null, micCtx = null, micRaf = null;
function checkAllOut(){
  if (document.querySelectorAll('.dg:not(.out)').length === 0){
    stopMic(); $('cstatus').textContent = '✓ E-verified. Wish accepted, and here is to a spectacular year ahead.';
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

/* bars fill when their form scrolls into view; the stamp slams once */
const io = new IntersectionObserver(es => es.forEach(e => {
  if (!e.isIntersecting) return;
  e.target.classList.add('in-view');
  if (e.target.id === 'stamp'){ setTimeout(() => { e.target.classList.add('slam'); bell(196, 0, 1, .12); setTimeout(showtime, 500); }, 200); }
  io.unobserve(e.target);
}), {root: scroller, threshold: .2});
document.querySelectorAll('#incSec,#dedSec,#stamp').forEach(x => io.observe(x));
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
