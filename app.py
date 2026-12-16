from pathlib import Path
import zipfile, textwrap

base = Path("/mnt/data/birthday-website")
assets = base / "assets"
assets.mkdir(parents=True, exist_ok=True)

app_code = r'''from pathlib import Path
import base64
import streamlit as st
import streamlit.components.v1 as components

# -------------------- CONFIG --------------------
st.set_page_config(
    page_title="Chapter 23 | Happy Birthday",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"

if "surprise_open" not in st.session_state:
    st.session_state.surprise_open = False
if "celebrated" not in st.session_state:
    st.session_state.celebrated = False

# -------------------- STYLING --------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

:root {
  --gold: #f4cf79;
  --purple: #9b7bff;
  --blue: #69b8ff;
  --muted: #a9abc2;
}
html, body, [data-testid="stAppViewContainer"] {
  background: #070914;
  color: #f7f5ff;
  font-family: 'DM Sans', sans-serif;
}
[data-testid="stHeader"] { background: rgba(0,0,0,0); }
[data-testid="stToolbar"] { right: 1rem; }
.block-container { max-width: 1180px; padding-top: 1.2rem; padding-bottom: 4rem; }
section[data-testid="stSidebar"] { background: #0b0d1b; }
h1, h2, h3 { font-family: 'Playfair Display', serif !important; color: #fff; }
p { color: #c6c7d8; }
.hero {
  position: relative; overflow: hidden; text-align: center;
  padding: 5.5rem 1.5rem 4.8rem; margin: 1rem 0 3rem;
  border: 1px solid rgba(255,255,255,.12); border-radius: 30px;
  background:
    radial-gradient(ellipse at 18% 15%, rgba(115,79,255,.27), transparent 38%),
    radial-gradient(ellipse at 82% 22%, rgba(42,150,255,.20), transparent 35%),
    radial-gradient(ellipse at 50% 100%, rgba(244,207,121,.12), transparent 45%),
    linear-gradient(135deg,#11152a,#090b17 65%,#111027);
  box-shadow: 0 25px 90px rgba(0,0,0,.35), inset 0 0 60px rgba(130,104,255,.05);
}
.hero:before, .hero:after {
  content:""; position:absolute; width:280px; height:280px; border-radius:50%;
  filter:blur(65px); opacity:.20; pointer-events:none;
}
.hero:before { background:#795cff; top:-150px; left:-80px; }
.hero:after { background:#329fff; bottom:-180px; right:-70px; }
.eyebrow { letter-spacing:.34em; text-transform:uppercase; color:var(--gold); font-size:.72rem; font-weight:700; }
.chapter {
  font-family:'Playfair Display',serif; font-size:clamp(4.4rem,12vw,9rem);
  line-height:1.02; margin:.45rem 0;
  background:linear-gradient(110deg,#fff 15%,#f4d58d 48%,#b7a4ff 80%);
  -webkit-background-clip:text; background-clip:text; color:transparent;
  text-shadow:0 0 45px rgba(193,164,255,.12);
}
.hero-sub { color:#d5d6e5; letter-spacing:.12em; font-size:clamp(.75rem,2vw,1rem); }
.hero-note { color:#9296b2; margin-top:1.5rem; font-size:.9rem; }
.section-kicker { color:var(--gold); letter-spacing:.25em; text-transform:uppercase; font-size:.68rem; font-weight:700; margin-bottom:.45rem; }
.section-title { font-family:'Playfair Display',serif; font-size:clamp(2rem,4vw,3rem); color:#fff; margin:0 0 .6rem; }
.section-copy { color:#aeb1c8; margin-bottom:1.4rem; }
.glass {
  background:linear-gradient(135deg,rgba(255,255,255,.085),rgba(255,255,255,.025));
  border:1px solid rgba(255,255,255,.13); border-radius:22px;
  padding:1.65rem; box-shadow:0 18px 55px rgba(0,0,0,.22);
}
.message { font-size:1.08rem; line-height:1.95; color:#e0e0ed; }
.gold { color:var(--gold); }
.memory-card {
  background:#111426; border:1px solid rgba(255,255,255,.11);
  border-radius:18px; padding:.65rem; height:100%;
  transition:transform .25s ease,border-color .25s ease;
}
.memory-card:hover { transform:translateY(-5px); border-color:rgba(244,207,121,.55); }
.memory-card img { width:100%; height:260px; object-fit:cover; border-radius:13px; display:block; }
.memory-caption { padding:.85rem .45rem .45rem; color:#c9c9d8; font-size:.9rem; }
.pill {
 display:inline-block; border:1px solid rgba(244,207,121,.35); color:#f4d58d;
 padding:.42rem .85rem; border-radius:100px; letter-spacing:.12em;
 text-transform:uppercase; font-size:.68rem; margin:.2rem;
}
.cake-panel {
 text-align:center; padding:2.2rem 1rem; border-radius:24px;
 background:radial-gradient(circle at 50% 15%,rgba(139,104,255,.22),transparent 48%),#101326;
 border:1px solid rgba(255,255,255,.12);
}
.cake { font-size:5rem; filter:drop-shadow(0 0 25px rgba(244,207,121,.24)); animation:bob 3s ease-in-out infinite; }
@keyframes bob { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-9px)} }
.number23 { font-family:'Playfair Display',serif; font-size:5rem; color:var(--gold); line-height:1; text-shadow:0 0 35px rgba(244,207,121,.22); }
.music-panel {
 display:flex; gap:1rem; align-items:center; padding:1.2rem 1.4rem;
 background:linear-gradient(110deg,rgba(124,93,255,.16),rgba(58,157,255,.09));
 border:1px solid rgba(255,255,255,.12); border-radius:20px;
}
.music-icon { width:54px;height:54px;border-radius:16px;display:grid;place-items:center;
 background:linear-gradient(135deg,#8b6bff,#398bdb);font-size:1.5rem;flex-shrink:0; }
.final-panel {
 text-align:center; padding:3.5rem 1.3rem; border-radius:28px;
 background:radial-gradient(ellipse at 50% 0%,rgba(244,207,121,.17),transparent 55%),
 linear-gradient(135deg,#17152a,#0b1020);
 border:1px solid rgba(244,207,121,.22);
}
.final-title { font-family:'Playfair Display',serif; font-size:clamp(2.1rem,6vw,4.4rem); color:#fff; }
.footer { text-align:center; color:#777d99; font-size:.78rem; padding:2.5rem 0 .5rem; letter-spacing:.08em; }
div.stButton > button {
  border:1px solid rgba(244,207,121,.5); color:#10101b;
  background:linear-gradient(100deg,#f4d58d,#c6a7ff);
  border-radius:100px; padding:.72rem 1.45rem; font-weight:700;
  transition:transform .2s ease,box-shadow .2s ease;
}
div.stButton > button:hover { transform:translateY(-2px); box-shadow:0 8px 28px rgba(171,139,255,.22); border-color:#f4d58d; }
div.stButton > button:focus { box-shadow:0 0 0 .15rem rgba(244,207,121,.25); }
hr { border-color:rgba(255,255,255,.10); margin:3rem 0; }
@media(max-width:700px) {
 .hero { padding:4rem 1rem 3.5rem; border-radius:22px; }
 .memory-card img { height:220px; }
 .glass { padding:1.25rem; }
 .music-panel { align-items:flex-start; }
}
</style>
""", unsafe_allow_html=True)

# -------------------- HELPERS --------------------
def section(kicker: str, title: str, copy: str = ""):
    st.markdown(
        f'<div class="section-kicker">{kicker}</div>'
        f'<div class="section-title">{title}</div>'
        f'<div class="section-copy">{copy}</div>',
        unsafe_allow_html=True,
    )

def show_confetti():
    components.html("""
    <div></div>
    <script>
    const colors = ['#f4cf79','#a78bfa','#60a5fa','#f9a8d4','#ffffff'];
    for (let i=0; i<110; i++) {
      const el=document.createElement('i');
      el.style.position='fixed'; el.style.left=Math.random()*100+'vw';
      el.style.top='-12px'; el.style.width=(5+Math.random()*7)+'px';
      el.style.height=(8+Math.random()*9)+'px';
      el.style.background=colors[Math.floor(Math.random()*colors.length)];
      el.style.opacity='.9'; el.style.borderRadius='2px';
      el.style.transform='rotate('+Math.random()*180+'deg)';
      el.style.zIndex='999999'; el.style.pointerEvents='none';
      document.body.appendChild(el);
      const duration=2600+Math.random()*2400;
      el.animate([{transform:'translateY(0) rotate(0deg)',opacity:1},
                  {transform:'translateY(105vh) rotate(720deg)',opacity:0}],
                  {duration:duration,easing:'cubic-bezier(.2,.7,.3,1)'});
      setTimeout(()=>el.remove(),duration);
    }
    </script>
    """, height=0)

# -------------------- HERO --------------------
st.markdown("""
<div class="hero">
  <div class="eyebrow">A day worth remembering · 17 December 2026</div>
  <div style="font-size:1.05rem;color:#e6e3f4;margin-top:1.4rem;letter-spacing:.22em;">IT'S YOUR DAY!</div>
  <div class="chapter">CHAPTER 23</div>
  <div class="hero-sub">23 YEARS OF MEMORIES, DREAMS &amp; ADVENTURES</div>
  <div class="hero-note">Another year. Another beautiful journey. A whole new chapter awaits.</div>
  <div style="margin-top:1.5rem;"><span class="pill">Celebrate · Dream · Shine</span></div>
</div>
""", unsafe_allow_html=True)

hero_col1, hero_col2, hero_col3 = st.columns([1, 1.2, 1])
with hero_col2:
    if st.button("✦  UNLOCK YOUR SURPRISE  ✦", use_container_width=True):
        st.session_state.surprise_open = True
        st.balloons()

if st.session_state.surprise_open:
    st.success("The surprise is yours. Here's to an unforgettable Chapter 23!")

st.markdown("---")

# -------------------- MESSAGE --------------------
section("A NOTE FROM THE HEART", "To My Brother ❤️", "Some bonds become stronger with every passing year.")
st.markdown("""
<div class="glass">
  <div class="message">
    Life gives us many relationships, but having a brother like you is something truly special.
    Through every laugh, every memory and every moment, you have always been an important part
    of my journey. As you step into Chapter 23, I wish you endless happiness, courage to chase
    your dreams, strength to overcome every challenge and success in everything you do.
    Never stop smiling, never stop dreaming and always keep shining.
    <br><br><span class="gold"><b>Happy 23rd Birthday, Brother!</b></span>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# -------------------- GALLERY --------------------
section("THE STORY SO FAR", "Five Moments. Countless Memories.", "A few snapshots from a lifetime of memories.")
captions = [
    "A memory to keep close.",
    "One for the storybooks.",
    "The moments that make us smile.",
    "Good times, always remembered.",
    "More memories still to come.",
]
for row_start in range(0, 5, 3):
    cols = st.columns(3)
    for offset, col in enumerate(cols):
        idx = row_start + offset
        if idx >= 5:
            continue
        image_path = ASSETS / f"photo{idx + 1}.jpg"
        with col:
            if image_path.exists():
                st.markdown('<div class="memory-card">', unsafe_allow_html=True)
                st.image(str(image_path), use_container_width=True)
                st.markdown(f'<div class="memory-caption"><b>Memory {idx+1:02d}</b><br>{captions[idx]}</div></div>', unsafe_allow_html=True)
            else:
                st.warning(f"Missing image: assets/photo{idx + 1}.jpg")

st.markdown("---")

# -------------------- CELEBRATION --------------------
section("MAKE A WISH", "The Chapter 23 Celebration", "Twenty-three looks good on you. Here's to everything still ahead.")
st.markdown("""
<div class="cake-panel">
  <div class="cake">🎂</div>
  <div class="number23">23</div>
  <div style="color:#d6d4e5;letter-spacing:.18em;font-size:.8rem;margin-top:.5rem;">CHEERS TO ANOTHER YEAR</div>
  <div style="color:#9da1ba;margin-top:.7rem;">Make a wish. Believe in it. Go make it happen.</div>
</div>
""", unsafe_allow_html=True)
celebrate_col1, celebrate_col2, celebrate_col3 = st.columns([1, 1.2, 1])
with celebrate_col2:
    if st.button("🎉  LET'S CELEBRATE  🎉", use_container_width=True):
        st.session_state.celebrated = True
        st.balloons()
        st.snow()
        show_confetti()
if st.session_state.celebrated:
    st.markdown('<div class="glass" style="text-align:center;margin-top:1rem;"><h3 class="gold">HAPPY BIRTHDAY! 🥂</h3><p>Your next chapter starts now. Make it legendary.</p></div>', unsafe_allow_html=True)

st.markdown("---")

# -------------------- MUSIC --------------------
section("PRESS PLAY", "Your Special Soundtrack", "A special song for a special person.")
music_path = ASSETS / "birthday_music.mp3"
st.markdown("""
<div class="music-panel">
  <div class="music-icon">♫</div>
  <div>
    <div style="font-weight:700;color:#fff;font-size:1.05rem;">A Special Song For You</div>
    <div style="color:#aeb1c8;font-size:.85rem;">Your birthday soundtrack · Chapter 23</div>
  </div>
</div>
""", unsafe_allow_html=True)
if music_path.exists():
    st.audio(str(music_path), format="audio/mp3")
else:
    st.info("Add your music file at assets/birthday_music.mp3 to enable the birthday soundtrack.")

st.markdown("---")

# -------------------- FINAL MESSAGE --------------------
section("ONE LAST THING", "A Message From Your Brother", "A few words today, and a promise for every tomorrow.")
st.markdown("""
<div class="glass">
  <div class="message" style="text-align:center;">
    23 is not just another number. It's another chapter, another opportunity and another beautiful beginning.
    <br><br>
    May this year bring you closer to every dream you have ever imagined. Keep growing, keep achieving and keep making memories.
    <br><br>
    No matter how old we get, you'll always be my brother, my friend and someone I'll always stand beside.
    <br><br><span class="gold"><b>HAPPY 23RD BIRTHDAY! ❤️</b></span>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="final-panel" style="margin-top:2rem;">
  <div class="eyebrow">The journey continues</div>
  <div class="final-title">HAPPY BIRTHDAY,<br>BROTHER!</div>
  <div style="font-family:'Playfair Display',serif;color:#f4d58d;font-size:1.5rem;margin-top:.8rem;">CHEERS TO 23 YEARS!</div>
  <div style="color:#b8bad0;letter-spacing:.16em;margin-top:1rem;">THE BEST IS YET TO COME.</div>
  <div style="font-size:1.6rem;margin-top:1.3rem;">✦ &nbsp; ✧ &nbsp; ✦</div>
</div>
""", unsafe_allow_html=True)

final_col1, final_col2, final_col3 = st.columns([1, 1.2, 1])
with final_col2:
    if st.button("💜  ONE MORE CELEBRATION!  💜", use_container_width=True):
        st.balloons()
        st.snow()
        show_confetti()

st.markdown('<div class="footer">MADE WITH LOVE · FOR CHAPTER 23 · 17 DECEMBER 2026</div>', unsafe_allow_html=True)
'''
req = "streamlit>=1.36.0\n"

(base / "app.py").write_text(app_code, encoding="utf-8")
(base / "requirements.txt").write_text(req, encoding="utf-8")
(base / "assets" / "UPLOAD_YOUR_5_PHOTOS_AND_MUSIC_HERE.txt").write_text(
    "Upload photo1.jpg through photo5.jpg and birthday_music.mp3 into this assets folder.\n",
    encoding="utf-8"
)

zip_path = Path("/mnt/data/birthday-website.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for p in base.rglob("*"):
        if p.is_file():
            z.write(p, p.relative_to(base.parent))

print(f"Created: {base / 'app.py'}")
print(f"Created: {base / 'requirements.txt'}")
print(f"Created: {zip_path}")
