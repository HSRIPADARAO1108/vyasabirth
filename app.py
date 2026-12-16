"""
Run this once from the folder that contains your app.py:

    python patch_site.py

It saves a backup (app_backup.py), then adds to the site:
  1. "Brother Value Index"  - an animated growth chart (MBA-style performance chart)
  2. "Awards & Honours"     - recognition cards
  3. Automatic section numbering (so numbers stay correct as sections are added)
Edit the "growth" and "awards" lists in CONFIG afterwards to personalise them.
"""
from pathlib import Path
import shutil

src = Path("app.py")
s = src.read_text(encoding="utf-8")
shutil.copy(src, "app_backup.py")


def swap(old, new):
    global s
    assert s.count(old) == 1, f"Anchor not found exactly once: {old[:40]!r}"
    s = s.replace(old, new, 1)


# ---------- 1. CONFIG data ----------
swap('    "captions": [', r'''    # Growth chart: [year label, milestone, index value 0-100]. Replace with his real milestones.
    "growth": [
        ["2004", "Launch", 6],
        ["2010", "School years", 20],
        ["2016", "Teen years", 36],
        ["2022", "Graduation", 56],
        ["2026", "MBA", 76],
        ["2027", "Target", 100],
    ],

    # Awards: [title, citation]
    "awards": [
        ["Best Brother of the Year", "Unanimous decision. There were no other nominees."],
        ["Chief Calm Officer", "For staying composed through deadlines, vivas and group projects."],
        ["Most Valuable Stakeholder", "Every family decision improves when he is in the room."],
        ["Future Leader Award", "Presented in advance, with full confidence in the outcome."],
    ],

    "captions": [''')

# ---------- 2. CSS ----------
swap("/* ===== closing ===== */", r"""/* ===== growth chart ===== */
.chart{border:1px solid var(--line);background:rgba(255,255,255,.03);padding:22px 14px;overflow-x:auto;scrollbar-width:thin}
.chart svg{min-width:560px;width:100%;display:block}
.chart .ln{fill:none;stroke:var(--gold);stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 2.8s ease}
.chart.in-view .ln{stroke-dashoffset:0}
.chart .garea{opacity:0;transition:opacity 1.6s ease 1.6s}
.chart.in-view .garea{opacity:1}
.chart .gdot{opacity:0;transition:opacity .5s ease}
.chart.in-view .gdot{opacity:1}
.chart .gt{fill:#c4cae3;font-size:12px;font-family:var(--sans);text-anchor:middle}
.chart .gy{fill:var(--gold2);font-size:13px;font-weight:600;font-family:var(--sans);text-anchor:middle}
.chart .gv{fill:#fff;font-size:12px;font-family:var(--sans);text-anchor:middle}
.chart .pulse{animation:pls 1.8s ease-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes pls{from{transform:scale(1);opacity:.7}to{transform:scale(3);opacity:0}}
.gnote{font-size:12px;color:#8f97b8;margin-top:12px}

/* ===== awards ===== */
.awards{display:grid;gap:16px}
@media(min-width:700px){.awards{grid-template-columns:1fr 1fr}}
.aw{display:flex;gap:18px;align-items:center;background:var(--paper);border:1px solid rgba(201,162,74,.4);padding:24px;transition:transform .4s,box-shadow .4s}
.aw:hover{transform:translateY(-4px);box-shadow:0 18px 36px rgba(10,16,32,.14)}
.medal{flex:none;width:62px;height:62px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:26px;color:#4a3410;
  background:radial-gradient(circle at 35% 30%,#f3dc9c,#c9a24a 60%,#8a6a22);box-shadow:0 0 0 4px rgba(201,162,74,.2)}
.aw h4{font-family:var(--serif);font-size:23px;line-height:1.2;color:var(--ink)}
.aw p{font-size:14px;color:var(--muted);margin-top:4px}

/* ===== closing ===== */""")

# ---------- 3. HTML sections ----------
swap("  <!-- 03 JOURNEY -->", r"""  <!-- GROWTH CHART -->
  <section class="sec dark2" id="growth" data-title="Performance">
    <div class="in">
      <div class="label rv"><b>X</b> PERFORMANCE CHART</div>
      <h2 class="rv">Brother <em>Value Index</em></h2>
      <p class="lead rv">Steady growth, no corrections, outlook strong.</p>
      <div class="chart rv" id="chart"></div>
      <p class="gnote">Source: one very proud brother. Figures are unaudited but entirely sincere.</p>
    </div>
  </section>

  <!-- 03 JOURNEY -->""")

swap("  <!-- 09 TOAST -->", r"""  <!-- AWARDS -->
  <section class="sec light" id="awards" data-title="Awards">
    <div class="in">
      <div class="label rv"><b>X</b> BOARD RECOGNITIONS</div>
      <h2 class="rv">Awards &amp; <em>Honours</em></h2>
      <p class="lead rv">Voted by a very biased board of directors.</p>
      <div class="awards" id="awardGrid"></div>
    </div>
  </section>

  <!-- 09 TOAST -->""")

# ---------- 4. JS ----------
swap("observeAll();\n</script>", r"""/* ---------- growth chart ---------- */
(function(){
  const G = CFG.growth || [], W = 600, H = 290, pl = 40, pr = 40, pt = 46, pb = 62;
  if (G.length < 2) return;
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
  $('chart').innerHTML = '<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Brother value index over the years">' +
    '<defs><linearGradient id="ga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9a24a" stop-opacity=".38"/><stop offset="1" stop-color="#c9a24a" stop-opacity="0"/></linearGradient></defs>' +
    grid + '<path class="garea" d="' + area + '" fill="url(#ga)"/>' +
    '<path class="ln" pathLength="1" d="' + line + '"/>' + marks + '</svg>';
})();

/* ---------- awards ---------- */
(CFG.awards || []).forEach((a, i) => {
  const d = document.createElement('div'); d.className = 'aw rv'; d.style.setProperty('--d', (i*.1) + 's');
  d.innerHTML = '<div class="medal">★</div><div><h4></h4><p></p></div>';
  d.querySelector('h4').textContent = a[0]; d.querySelector('p').textContent = a[1];
  $('awardGrid').appendChild(d);
});

/* ---------- keep section numbers in order ---------- */
document.querySelectorAll('.label b').forEach((b, i) => { b.textContent = pad(i+1); });

observeAll();
</script>""")

src.write_text(s, encoding="utf-8")
print("Done. Backup saved as app_backup.py. Now run:  streamlit run app.py")
