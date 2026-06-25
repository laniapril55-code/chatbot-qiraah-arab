"""
Ustaz Qari' - Chatbot Latihan Membaca Teks Arab (Qira'ah) | VERSI WEB
==============================================================================
Proyek UAS - Program Studi Pendidikan Bahasa Arab.

Versi web dengan Flask. Tampilan ditulis langsung di berkas ini lewat
render_template_string. API key dibaca dari .env dan tetap di sisi server.

Cara pakai:  python web.py   lalu buka  http://127.0.0.1:5000
"""

import os
import sys

try:
    import requests
    from flask import Flask, request, jsonify, render_template_string
    from dotenv import load_dotenv
except ImportError:
    print("Sebagian library belum terpasang.")
    print("Jalankan dulu:  pip install -r requirements.txt")
    sys.exit(1)

from qiraah_config import BOT_PERSONA, READING_MENU, GROQ_URL, MODEL_AI

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

server = Flask(__name__)


LAMAN = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Ustaz Qari' — Latihan Membaca Teks Arab</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@300;400;500;600&family=Scheherazade+New:wght@400;700&display=swap" rel="stylesheet">
<script src="https://cdnjs.cloudflare.com/ajax/libs/marked/4.3.0/marked.min.js"></script>
<style>
  :root{
    --indigo:#4f46e5; --indigo-d:#3730a3; --indigo-l:#6d28d9;
    --amber:#f59e0b; --paper:#f8f5ef; --bg:#eef0fb; --ink:#222033; --soft:#76748c; --line:#e7e3da;
  }
  *{box-sizing:border-box;margin:0;padding:0;}
  html,body{height:100%;}
  body{font-family:'Rubik',system-ui,sans-serif;color:var(--ink);
    background:radial-gradient(1000px 520px at 15% -10%, #dfe2fb 0%, transparent 60%), var(--bg);
    display:flex;align-items:center;justify-content:center;padding:16px;}
  .shell{width:100%;max-width:860px;height:93vh;max-height:900px;background:var(--paper);
    border-radius:22px;overflow:hidden;display:flex;flex-direction:column;
    box-shadow:0 20px 50px rgba(79,70,229,.20);}
  .head{background:linear-gradient(120deg,var(--indigo-d),var(--indigo) 55%,var(--indigo-l));
    color:#fff;padding:18px 22px;display:flex;align-items:center;gap:14px;}
  .crest{width:52px;height:52px;flex:0 0 52px;border-radius:14px;background:rgba(255,255,255,.16);
    display:flex;align-items:center;justify-content:center;font-size:26px;border:1px solid rgba(255,255,255,.25);}
  .head h1{font-size:1.2rem;font-weight:600;}
  .head h1 .ar{font-family:'Scheherazade New',serif;color:#ffd98a;font-weight:700;}
  .head p{font-size:.8rem;opacity:.92;font-weight:300;margin-top:2px;}
  .on{display:inline-flex;align-items:center;gap:6px;font-size:.7rem;margin-top:6px;
    background:rgba(255,255,255,.14);padding:3px 10px;border-radius:20px;}
  .pip{width:8px;height:8px;border-radius:50%;background:#ffd98a;}
  .picker{display:flex;gap:8px;padding:13px 16px;background:var(--paper);border-bottom:1px solid var(--line);overflow-x:auto;}
  .picker::-webkit-scrollbar{display:none;}
  .pick{flex:0 0 auto;display:flex;align-items:center;gap:7px;padding:9px 15px;border-radius:13px;cursor:pointer;
    background:#fff;border:1.5px solid var(--line);font-size:.84rem;font-weight:500;white-space:nowrap;transition:.18s;}
  .pick:hover{border-color:var(--indigo-l);}
  .pick.sel{background:linear-gradient(120deg,var(--indigo),var(--indigo-l));color:#fff;border-color:transparent;
    box-shadow:0 4px 12px rgba(79,70,229,.3);}
  .feed{flex:1;overflow-y:auto;padding:20px 18px;display:flex;flex-direction:column;gap:15px;
    background:linear-gradient(180deg,#fffdf8,var(--paper));}
  .feed::-webkit-scrollbar{width:8px;} .feed::-webkit-scrollbar-thumb{background:#dad5cb;border-radius:10px;}
  .tag{align-self:center;background:#e7e6fb;color:var(--indigo-d);font-size:.73rem;font-weight:600;
    padding:5px 14px;border-radius:18px;border:1px solid #d4d2f3;}
  .line{display:flex;gap:10px;max-width:87%;animation:up .25s ease;}
  @keyframes up{from{opacity:0;transform:translateY(6px);}to{opacity:1;transform:none;}}
  .line.me{align-self:flex-end;flex-direction:row-reverse;}
  .line.it{align-self:flex-start;}
  .face{width:36px;height:36px;flex:0 0 36px;border-radius:12px;display:flex;align-items:center;justify-content:center;
    font-size:1.05rem;background:#fff;border:1px solid var(--line);}
  .line.me .face{background:var(--indigo-d);}
  .balloon{padding:12px 15px;border-radius:14px;font-size:.92rem;line-height:1.8;unicode-bidi:plaintext;overflow-wrap:anywhere;}
  .line.it .balloon{background:#fff;border:1px solid var(--line);border-left:3px solid var(--amber);border-top-left-radius:3px;}
  .line.me .balloon{background:var(--indigo);color:#fff;border-top-right-radius:3px;}
  .balloon p{margin:0 0 7px;} .balloon p:last-child{margin-bottom:0;}
  .balloon strong{color:var(--indigo-d);}
  .balloon ul,.balloon ol{margin:5px 0 7px;padding-inline-start:20px;} .balloon li{margin:3px 0;}
  .balloon table{border-collapse:collapse;width:100%;margin:7px 0;font-size:.86rem;}
  .balloon th,.balloon td{border:1px solid var(--line);padding:5px 9px;text-align:start;}
  .balloon th{background:#eeedfb;color:var(--indigo-d);}
  [dir=rtl]{font-family:'Scheherazade New',serif;font-size:1.25em;}
  .dotz{display:flex;gap:5px;align-items:center;padding:14px 15px;}
  .dotz span{width:8px;height:8px;border-radius:50%;background:var(--indigo-l);animation:wob 1.3s infinite ease-in-out;}
  .dotz span:nth-child(2){animation-delay:.18s;} .dotz span:nth-child(3){animation-delay:.36s;}
  @keyframes wob{0%,80%,100%{transform:scale(.6);opacity:.5;}40%{transform:scale(1);opacity:1;}}
  .bar{padding:13px 16px;background:var(--paper);border-top:1px solid var(--line);}
  .field{display:flex;align-items:flex-end;gap:10px;background:#fff;border:1.5px solid var(--line);
    border-radius:18px;padding:5px 5px 5px 15px;}
  .field:focus-within{border-color:var(--indigo-l);box-shadow:0 0 0 3px rgba(109,40,217,.13);}
  textarea{flex:1;border:none;outline:none;resize:none;font-family:inherit;font-size:.92rem;line-height:1.5;
    max-height:120px;background:transparent;color:var(--ink);padding:8px 0;}
  .go{width:42px;height:42px;flex:0 0 42px;border-radius:12px;border:none;cursor:pointer;font-size:18px;
    background:linear-gradient(120deg,var(--indigo),var(--indigo-l));color:#fff;display:flex;align-items:center;justify-content:center;}
  .go:disabled{opacity:.45;cursor:not-allowed;}
  .memo{text-align:center;font-size:.7rem;color:var(--soft);margin-top:8px;}
  @media(max-width:600px){body{padding:0;}.shell{height:100vh;max-height:none;border-radius:0;}.line{max-width:93%;}}
</style>
</head>
<body>
  <div class="shell">
    <div class="head">
      <div class="crest">📖</div>
      <div>
        <h1><span class="ar">Ustaz Qari'</span> — Latihan Membaca Teks Arab</h1>
        <p>Belajar membaca & memahami teks Arab pendek untuk pemula</p>
        <span class="on"><span class="pip"></span> Siap membaca</span>
      </div>
    </div>
    <div class="picker" id="picker"></div>
    <div class="feed" id="feed"></div>
    <div class="bar">
      <div class="field">
        <textarea id="tulis" rows="1" placeholder="Tulis atau tempel di sini..."></textarea>
        <button class="go" id="go">➤</button>
      </div>
      <div class="memo">Tekan Enter untuk kirim • jawaban AI bisa keliru, tetap cek ke guru/kitab.</div>
    </div>
  </div>
<script>
  const MENU = {{ menu|tojson }};
  let pilihan = 0, jalan = false, percakapan = [];
  const feed = document.getElementById('feed');
  const tulis = document.getElementById('tulis');
  const go = document.getElementById('go');
  const picker = document.getElementById('picker');

  function turun(){ feed.scrollTop = feed.scrollHeight; }

  function tulisPesan(sisi, teks, md){
    const line = document.createElement('div');
    line.className = 'line ' + (sisi === 'me' ? 'me' : 'it');
    const face = document.createElement('div');
    face.className = 'face';
    face.textContent = sisi === 'me' ? '🧑‍🎓' : '🧑‍🏫';
    const bal = document.createElement('div');
    bal.className = 'balloon';
    if (md && window.marked) bal.innerHTML = marked.parse(teks);
    else bal.textContent = teks;
    line.appendChild(face); line.appendChild(bal);
    feed.appendChild(line); turun();
  }

  function tempelTag(t){
    const d = document.createElement('div');
    d.className = 'tag'; d.textContent = t;
    feed.appendChild(d); turun();
  }

  function menunggu(on){
    let t = document.getElementById('tunggu');
    if (on){
      if (t) return;
      t = document.createElement('div'); t.className = 'line it'; t.id = 'tunggu';
      t.innerHTML = '<div class="face">🧑‍🏫</div><div class="balloon dotz"><span></span><span></span><span></span></div>';
      feed.appendChild(t); turun();
    } else if (t){ t.remove(); }
  }

  async function kirim(){
    const teks = tulis.value.trim();
    if (!teks || jalan) return;
    tulisPesan('me', teks, false);
    percakapan.push({role:'user', content:teks});
    tulis.value = ''; tulis.style.height = 'auto';
    jalan = true; go.disabled = true; menunggu(true);
    try{
      const res = await fetch('/baca', {
        method:'POST', headers:{'Content-Type':'application/json'},
        body: JSON.stringify({aktivitas: pilihan, percakapan: percakapan})
      });
      const data = await res.json();
      menunggu(false);
      tulisPesan('it', data.jawaban, true);
      percakapan.push({role:'assistant', content:data.jawaban});
    }catch(e){
      menunggu(false);
      tulisPesan('it', '⚠️ Gagal terhubung ke server. Pastikan aplikasi masih jalan (python web.py).', false);
    }finally{
      jalan = false; go.disabled = false; tulis.focus();
    }
  }

  function gantiAktivitas(i){
    pilihan = i; percakapan = []; feed.innerHTML = '';
    [...picker.children].forEach((p, idx) => p.classList.toggle('sel', idx === i));
    tulisPesan('it', 'بِسْمِ اللهِ! Saya <strong>Ustaz Qari\\'</strong>, ayo kita latihan membaca teks Arab pelan-pelan 😊', true);
    tempelTag('Aktivitas: ' + MENU[i].label);
    tulisPesan('it', MENU[i].intro, false);
    tulis.focus();
  }

  MENU.forEach((m, i) => {
    const p = document.createElement('div');
    p.className = 'pick' + (i === 0 ? ' sel' : '');
    p.textContent = m.icon + ' ' + m.label;
    p.onclick = () => gantiAktivitas(i);
    picker.appendChild(p);
  });
  go.onclick = kirim;
  tulis.addEventListener('input', () => { tulis.style.height='auto'; tulis.style.height = Math.min(tulis.scrollHeight,120)+'px'; });
  tulis.addEventListener('keydown', (e) => { if (e.key === 'Enter' && !e.shiftKey){ e.preventDefault(); kirim(); } });
  gantiAktivitas(0);
</script>
</body>
</html>"""


@server.route("/")
def beranda():
    """Halaman utama."""
    return render_template_string(LAMAN, menu=READING_MENU)


@server.route("/baca", methods=["POST"])
def baca():
    """Menerima pesan, meneruskan ke AI, mengembalikan jawaban."""
    if not api_key:
        return jsonify(
            {
                "jawaban": "⚠️ GROQ_API_KEY belum diatur. Salin .env.example menjadi .env "
                "lalu isi API key (gratis dari https://console.groq.com/keys)."
            }
        )

    data = request.get_json(force=True)
    try:
        i = int(data.get("aktivitas", 0))
    except (TypeError, ValueError):
        i = 0
    riwayat = data.get("percakapan", [])
    item = READING_MENU[i] if 0 <= i < len(READING_MENU) else READING_MENU[0]

    pesan = [{"role": "system", "content": BOT_PERSONA + "\n" + item["brief"]}]
    pesan.extend(riwayat)

    try:
        r = requests.post(
            GROQ_URL,
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={"model": MODEL_AI, "messages": pesan, "temperature": 0.6},
            timeout=60,
        )
        r.raise_for_status()
        jawaban = r.json()["choices"][0]["message"]["content"]
    except requests.exceptions.HTTPError:
        jawaban = f"⚠️ Server API bermasalah (kode {r.status_code}). Cek API key / model."
    except requests.exceptions.RequestException:
        jawaban = "⚠️ Koneksi ke API gagal. Coba lagi sebentar."

    return jsonify({"jawaban": jawaban})


if __name__ == "__main__":
    print("=" * 56)
    print("  Ustaz Qari' (web) berjalan!")
    print("  Buka di browser:  http://127.0.0.1:5000")
    print("  Tekan CTRL+C untuk berhenti.")
    print("=" * 56)
    server.run(debug=True, port=5000)
