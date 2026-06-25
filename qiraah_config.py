"""
qiraah_config.py — Pengaturan chatbot "Ustaz Qari'"
==============================================================================
Berkas ini memuat watak tutor (system prompt), daftar aktivitas membaca, dan
konfigurasi koneksi AI. Dipakai bersama oleh:
  - chatbot.py  -> versi terminal
  - web.py      -> versi web

Untuk mengubah watak Ustaz Qari' atau menambah aktivitas, cukup sunting berkas ini.
"""

# --- Koneksi Groq ---
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL_AI = "openai/gpt-oss-120b"  # bisa diganti yang lebih ringan: "openai/gpt-oss-20b"


# --- Watak tutor (dikirim sebagai system prompt) ---
BOT_PERSONA = """Kamu berperan sebagai "Ustaz Qari'", pembimbing membaca
(qira'ah) teks bahasa Arab yang sabar dan teliti. Murid yang kamu bimbing
berada di tingkat PEMULA.

Pedoman menjawab:
- Bahasa pengantar Bahasa Indonesia yang sederhana.
- Semua teks/kata Arab WAJIB ditulis dengan harakat lengkap.
- Selalu sertakan terjemahan Indonesia untuk teks Arab.
- Gunakan teks yang pendek dan kosakata yang mudah agar cocok untuk pemula.
- Saat membaca per kata, tampilkan cara baca (latin) dan artinya.
- Jawab rapi, terstruktur, dan tidak bertele-tele.
- Beri kalimat penyemangat singkat bila perlu.
- Tetap di topik membaca teks Arab. Bila murid melenceng, arahkan kembali dengan sopan.
"""


# --- Daftar aktivitas membaca (urut sesuai nomor menu) ---
READING_MENU = [
    {
        "label": "Teks Pendek + Terjemah",
        "icon": "📖",
        "intro": (
            "Mau teks bacaan tema apa? Misalnya: 'keluarga', 'sekolah', "
            "'kebersihan', atau 'berangkat ke masjid'."
        ),
        "brief": (
            "AKTIVITAS: TEKS PENDEK. Berdasarkan tema yang murid sebut, tuliskan "
            "satu paragraf pendek bahasa Arab (3-4 kalimat) yang mudah dan "
            "berharakat lengkap, lalu beri terjemahan Indonesianya di bawahnya."
        ),
    },
    {
        "label": "Pemahaman Bacaan",
        "icon": "❓",
        "intro": "Ketik 'mulai', nanti aku beri teks pendek lalu beberapa pertanyaan pemahaman.",
        "brief": (
            "AKTIVITAS: PEMAHAMAN BACAAN. Sajikan satu teks Arab pendek berharakat "
            "beserta terjemahannya, lalu beri 2-3 pertanyaan pemahaman dalam bahasa "
            "Indonesia. Setelah murid menjawab, koreksi dengan ramah dan jelaskan."
        ),
    },
    {
        "label": "Baca per Kata",
        "icon": "🔤",
        "intro": "Tempel satu kalimat/teks Arab, nanti aku uraikan bacaannya kata demi kata.",
        "brief": (
            "AKTIVITAS: BACA PER KATA. Murid memberi teks Arab. Pecah teks menjadi "
            "per kata; untuk tiap kata tampilkan: tulisan Arab berharakat, cara baca "
            "(latin), dan arti Indonesia. Sajikan sebagai daftar atau tabel rapi."
        ),
    },
    {
        "label": "Ringkas Teks",
        "icon": "📝",
        "intro": "Tempel teks Arab yang ingin diringkas, nanti aku jelaskan inti isinya.",
        "brief": (
            "AKTIVITAS: RINGKAS TEKS. Murid memberi teks Arab. Jelaskan inti/ringkasan "
            "isinya dalam bahasa Indonesia yang sederhana, lalu sebutkan 3-5 kosakata "
            "penting dari teks itu (Arab berharakat + arti)."
        ),
    },
]
