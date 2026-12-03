"""Tanvir · Arab tili A0 — audio sahifalari (GitHub Pages uchun statik sayt).
Har dars: /1/ ... /6/  ->  kitobdagi QR shu manzilga olib boradi.
"""
import os, html

BASE = "https://azam2111.github.io/a0-audio"

L = [
    (1, "Tanishuv", "التَّعَارُفُ", "#1F6B4F", "#E7F0EB", [
        ("L1_lugat", "1. Lugʻat", "", "Soʻzlarni eshiting va har biridan keyin takrorlang."),
        ("L1_dialog", "3. Oʻqish · suhbat", "التَّعَارُفُ", "Ahmad va Anvar tanishmoqda."),
    ]),
    (2, "Kasblar", "الْمِهَنُ", "#1F5A8A", "#E7EEF6", [
        ("L2_lugat", "1. Lugʻat", "", "Soʻzlarni eshiting va har biridan keyin takrorlang."),
        ("L2_dialog", "3. Oʻqish · suhbat", "مَا مِهْنَتُكَ؟", "Anvar, ustoz Ahmad va Zayd."),
    ]),
    (3, "Oila", "الْعَائِلَةُ", "#7B3F61", "#F4E9EF", [
        ("L3_lugat", "1. Lugʻat", "", "Soʻzlarni eshiting va har biridan keyin takrorlang."),
        ("L3_sonlar_1-10", "2. Qoidalar · sonlar", "١ – ١٠", "1 dan 10 gacha sonlar."),
        ("L3_dialog1", "3. Oʻqish · suhbat", "صُورَةُ عَائِلَتِي", "Anvar va Zayd."),
        ("L3_dialog2", "3. Oʻqish · suhbat", "فِي الْغُرْفَةِ", "Ustoz va talaba."),
    ]),
    (4, "Oilam bilan bir kun", "يَوْمٌ مَعَ عَائِلَتِي", "#45408C", "#ECEBF7", [
        ("L4_lugat", "1. Lugʻat", "", "Soʻzlarni eshiting va har biridan keyin takrorlang."),
        ("L4_dialog", "3. Oʻqish · suhbat", "يَوْمٌ مَعَ عَائِلَتِي", "Anvar va Zayd."),
    ]),
    (5, "Uyda", "فِي الْبَيْتِ", "#1F6F78", "#E3F1F2", [
        ("L5_lugat", "1. Lugʻat", "", "Soʻzlarni eshiting va har biridan keyin takrorlang."),
        ("L5_matn1", "3. Oʻqish · 1-matn", "", "Birinchi rasm boʻyicha matn."),
        ("L5_matn2", "3. Oʻqish · 2-matn", "", "Ikkinchi rasm boʻyicha matn."),
    ]),
    (6, "Doʻstlarim", "أَصْدِقَائِي", "#5F6B2B", "#EEF1E1", [
        ("L6_lugat", "1. Lugʻat", "", "Soʻzlarni eshiting va har biridan keyin takrorlang."),
        ("L6_matn1", "3. Oʻqish · 1-matn", "", "Maktabda: sinf, ustoz va doʻstlar."),
        ("L6_matn2", "3. Oʻqish · 2-matn", "بَعْدَ الدَّرْسِ", "Darsdan keyin: Ahmad, doʻstlari va Mahmud."),
    ]),
]

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:#FAF8F4;color:#1E1E1E;-webkit-text-size-adjust:100%}
.wrap{max-width:560px;margin:0 auto;padding:16px 16px 40px}
header{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:6px 0 14px}
header img{height:30px;width:auto}
.tag{font-size:12px;font-weight:700;letter-spacing:.06em;color:#fff;background:var(--a);padding:5px 10px;border-radius:99px;white-space:nowrap}
.hero{background:var(--a);color:#fff;border-radius:18px;padding:18px 18px 16px;margin-bottom:16px}
.hero small{display:block;font-size:13px;opacity:.85;margin-bottom:4px}
.hero h1{font-size:22px;line-height:1.25}
.hero .ar{font-family:"Noto Naskh Arabic","Amiri","Traditional Arabic",serif;font-size:26px;line-height:1.9;direction:rtl;text-align:right;margin-top:2px}
.hint{font-size:14px;line-height:1.45;color:#555;margin:0 2px 14px}
.trk{background:#fff;border:1px solid #E6E1D8;border-radius:14px;padding:12px 14px 12px;margin-bottom:12px}
.trk .h{display:flex;justify-content:space-between;align-items:baseline;gap:10px}
.trk b{font-size:15px;color:var(--a)}
.trk .ar{font-family:"Noto Naskh Arabic","Amiri","Traditional Arabic",serif;font-size:21px;line-height:1.9;direction:rtl}
.trk p{font-size:13.5px;color:#666;margin:2px 0 8px}
audio{width:100%;height:40px}
.nav{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.nav a{flex:1 0 28%;text-align:center;text-decoration:none;font-weight:700;font-size:14px;color:var(--a);background:var(--s);border-radius:10px;padding:10px 4px}
.nav a.on{background:var(--a);color:#fff}
footer{margin-top:22px;font-size:12px;color:#888;text-align:center;line-height:1.5}
footer a{color:#888}
.grid a{display:block;text-decoration:none;color:#fff;border-radius:14px;padding:14px 16px;margin-bottom:10px}
.grid a small{display:block;font-size:12.5px;opacity:.85}
.grid a span{font-size:18px;font-weight:700}
"""

FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Noto+Naskh+Arabic:wght@500&display=swap" rel="stylesheet">'


def head(title, acc, soft, rel):
    return (f'<!DOCTYPE html><html lang="uz"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(title)}</title>{FONT}<link rel="icon" href="{rel}logo_mark.png">'
            f'<style>:root{{--a:{acc};--s:{soft}}}{CSS}</style></head><body><div class="wrap">'
            f'<header><img src="{rel}logo_dark.png" alt="Bayyina"><span class="tag">Tanvir · Arab tili · A0</span></header>')


FOOT = ('<footer>© Bayyina onlayn arab tili akademiyasi, 2026<br>'
        'Audio faqat kitob egalari uchun. Ruxsatsiz tarqatish joiz emas.<br>'
        '<a href="https://t.me/bayyina_arabtili">t.me/bayyina_arabtili</a></footer></div></body></html>')


def nav(cur, rel):
    return '<div class="nav">' + "".join(
        f'<a class="{"on" if n == cur else ""}" href="{rel}{n}/">{n}-dars</a>' for n, *_ in L) + '</div>'


for n, uz, ar, acc, soft, tracks in L:
    os.makedirs(str(n), exist_ok=True)
    body = head(f"{n}-dars · {uz} — audio", acc, soft, "../")
    body += (f'<div class="hero"><small>{n}-dars · audio</small><h1>{html.escape(uz)}</h1>'
             f'<div class="ar">{ar}</div></div>')
    body += '<p class="hint">Audiolar kitobdagi tartibda. Avval tinglang, keyin kitobga qarab ovoz chiqarib takrorlang.</p>'
    for f, label, art, desc in tracks:
        body += (f'<div class="trk"><div class="h"><b>{html.escape(label)}</b>'
                 + (f'<span class="ar">{art}</span>' if art else '') + '</div>'
                 f'<p>{html.escape(desc)}</p>'
                 f'<audio controls preload="none" src="../audio/{f}.mp3"></audio></div>')
    body += nav(n, "../") + FOOT
    open(f"{n}/index.html", "w", encoding="utf-8").write(body)

# ---------- har audio uchun alohida sahifa: /N/<slug>/ (kitobdagi har QR shu yerga) ----------
def slug(f):
    k = f.split("_", 1)[1]
    return {"dialog": "suhbat", "dialog1": "suhbat1", "dialog2": "suhbat2", "sonlar_1-10": "sonlar"}.get(k, k)

ONE_CSS = """
.one{background:#fff;border:1px solid #E6E1D8;border-radius:22px;padding:26px 18px 22px;text-align:center}
.one .ar{font-family:"Noto Naskh Arabic","Amiri","Traditional Arabic",serif;font-size:30px;line-height:1.8;direction:rtl;color:var(--a)}
.one p{font-size:15px;color:#666;margin:4px 0 18px}
.pp{width:132px;height:132px;border-radius:50%;border:0;background:var(--a);color:#fff;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;box-shadow:0 8px 24px rgba(0,0,0,.18);-webkit-tap-highlight-color:transparent}
.pp svg{width:54px;height:54px;fill:#fff}
.bar{margin:22px 4px 4px}
.bar input{width:100%;accent-color:var(--a);height:28px}
.tm{display:flex;justify-content:space-between;font-size:13px;color:#777;font-variant-numeric:tabular-nums}
.sp{display:flex;justify-content:center;gap:8px;margin-top:16px}
.sp button{border:0;border-radius:99px;padding:9px 16px;font-weight:700;font-size:14px;background:var(--s);color:var(--a);cursor:pointer}
.sp button.on{background:var(--a);color:#fff}
.back{display:block;text-align:center;margin-top:18px;font-weight:700;font-size:14px;color:var(--a);text-decoration:none}
"""
PLAY = '<svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg>'
PAUSE = '<svg viewBox="0 0 24 24"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg>'
JS = """<script>
const a=document.getElementById('a'),b=document.getElementById('pp'),r=document.getElementById('r'),c=document.getElementById('c'),d=document.getElementById('d');
const f=s=>isFinite(s)?Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0'):'0:00';
b.onclick=()=>a.paused?a.play():a.pause();
a.onplay=()=>b.innerHTML=PAUSE;a.onpause=a.onended=()=>b.innerHTML=PLAY;
a.onloadedmetadata=()=>{r.max=a.duration;d.textContent=f(a.duration)};
a.ontimeupdate=()=>{r.value=a.currentTime;c.textContent=f(a.currentTime)};
r.oninput=()=>a.currentTime=r.value;if(a.readyState>0)a.onloadedmetadata();
document.querySelectorAll('.sp button').forEach(x=>x.onclick=()=>{a.playbackRate=+x.dataset.r;document.querySelectorAll('.sp button').forEach(y=>y.classList.toggle('on',y===x))});
</script>"""

for n, uz, ar, acc, soft, tracks in L:
    for f, label, art, desc in tracks:
        sl = slug(f)
        os.makedirs(f"{n}/{sl}", exist_ok=True)
        body = head(f"{n}-dars · {label} — audio", acc, soft, "../../").replace("</style>", ONE_CSS + "</style>")
        body += (f'<div class="hero"><small>{n}-dars · {html.escape(uz)}</small><h1>{html.escape(label.split(". ",1)[-1])}</h1></div>'
                 f'<div class="one">' + (f'<div class="ar">{art}</div>' if art else '') +
                 f'<p>{html.escape(desc)}</p>'
                 f'<button class="pp" id="pp" aria-label="Tinglash">{PLAY}</button>'
                 f'<div class="bar"><input id="r" type="range" min="0" max="1" step="0.1" value="0">'
                 f'<div class="tm"><span id="c">0:00</span><span id="d">0:00</span></div></div>'
                 f'<div class="sp"><button data-r="0.75">0.75×</button><button data-r="1" class="on">1×</button><button data-r="1.25">1.25×</button></div>'
                 f'<audio id="a" preload="metadata" src="../../audio/{f}.mp3"></audio></div>'
                 f'<a class="back" href="../">← {n}-darsning barcha audiolari</a>')
        body += JS.replace("PLAY;", repr(PLAY) + ";").replace("PAUSE;", repr(PAUSE) + ";") + FOOT
        open(f"{n}/{sl}/index.html", "w", encoding="utf-8").write(body)
        print(f"{BASE}/{n}/{sl}/")

idx = head("Tanvir · Arab tili A0 — audio", "#1F6B4F", "#E7F0EB", "")
idx += '<div class="hero"><small>Kitob audiolari</small><h1>Tanvir · Arab tili A0</h1></div>'
idx += '<p class="hint">Darsni tanlang. Kitobdagi har dars boshidagi QR kod ham toʻgʻri shu sahifaga olib keladi.</p><div class="grid">'
for n, uz, ar, acc, soft, tracks in L:
    idx += f'<a href="{n}/" style="background:{acc}"><small>{n}-dars · {len(tracks)} ta audio</small><span>{html.escape(uz)}</span></a>'
idx += '</div>' + FOOT
open("index.html", "w", encoding="utf-8").write(idx)
open(".nojekyll", "w").write("")
print("ok")
