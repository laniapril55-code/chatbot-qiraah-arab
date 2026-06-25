# 📖 Ustaz Qari' — Chatbot Latihan Membaca Teks Arab (Qira'ah)

Aplikasi chatbot berbasis AI untuk melatih **membaca dan memahami teks bahasa
Arab (qira'ah)**. Chatbot berperan sebagai **"Ustaz Qari'"**, pembimbing membaca
yang sabar dan teliti untuk pelajar tingkat pemula.

Tersedia dalam **dua tampilan**:

- 💻 **Terminal** (`chatbot.py`) — percakapan langsung di terminal (wajib).
- 🌐 **Web** (`web.py`) — antarmuka chat di browser, halaman ditulis inline.

Dibuat untuk **Ujian Akhir Semester (UAS)** — Program Studi Pendidikan Bahasa Arab.

---

## 👤 Identitas Mahasiswa

- **Nama:** Apriliani Sapitri
- **NIM:** 1232030128

---

## 🎯 Maharah & Level

- **Maharah:** Qira'ah (membaca & memahami teks)
- **Level sasaran:** Pemula

**Alasan memilih maharah ini:** kemampuan membaca (qira'ah) adalah pintu untuk
memahami teks-teks berbahasa Arab. Pemula sering kesulitan karena teks Arab
umumnya tanpa harakat dan jarang ada yang membimbing membacanya kata per kata.
"Ustaz Qari'" hadir untuk menyajikan teks pendek berharakat, melatih pemahaman
bacaan, menuntun membaca kata demi kata, hingga meringkas isi teks — semuanya
disertai terjemahan agar pemula tidak cepat menyerah.

---

## 🤖 Layanan API yang Digunakan

Aplikasi memakai **Groq API** (gratis) dengan model `openai/gpt-oss-120b`.
Groq dipilih karena cepat, gratis, dan mudah didaftarkan tanpa kartu kredit.
Untuk respons lebih ringan, model bisa diganti `openai/gpt-oss-20b` pada berkas
`qiraah_config.py`.

> 🔒 API key disimpan di berkas `.env` dan **tidak diunggah ke GitHub** (diatur
> lewat `.gitignore`). Pada versi web, API key tetap aman di sisi server.

---

## ✨ Fitur

- 💬 Dua tampilan: terminal dan web (responsif)
- 🧠 Mengingat alur percakapan dalam satu sesi
- 🗂️ **4 aktivitas membaca:**
  1. **📖 Teks Pendek + Terjemah** — teks Arab pendek sesuai tema + artinya
  2. **❓ Pemahaman Bacaan** — teks + pertanyaan pemahaman beserta koreksi
  3. **🔤 Baca per Kata** — uraian bacaan kata demi kata (latin + arti)
  4. **📝 Ringkas Teks** — inti isi teks + kosakata penting
- 👨‍🏫 Salam pembuka khas Ustaz Qari'
- 🚪 Perintah keluar kapan saja (`keluar` / `exit` / `quit`) di versi terminal
- 🔁 Ganti aktivitas tanpa menutup aplikasi
- 📜 Teks Arab tampil berharakat dengan dukungan arah kanan-ke-kiri (RTL)
- 🛡️ Tahan banting: tidak crash saat koneksi atau API bermasalah

---

## ⚙️ Cara Memasang & Menjalankan

**1. Pastikan Python 3.8+ terpasang**
```bash
python --version
```

**2. Masuk ke folder proyek**
```bash
cd chatbot-qiraah-arab
```

**3. Pasang library**
```bash
pip install -r requirements.txt
```

**4. Siapkan API key** (gratis di https://console.groq.com/keys)
```bash
cp .env.example .env
```
Buka `.env`, lalu isi:
```
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxx
```

**5. Jalankan**
```bash
python chatbot.py     # versi terminal
python web.py         # versi web -> buka http://127.0.0.1:5000
```

---

## 🗃️ Struktur Proyek

```
chatbot-qiraah-arab/
├── chatbot.py         # Aplikasi versi terminal
├── web.py             # Aplikasi versi web (Flask, HTML inline)
├── qiraah_config.py   # Watak tutor & daftar aktivitas (dipakai bersama)
├── requirements.txt   # Daftar library Python
├── .env.example       # Contoh berkas variabel lingkungan
├── .gitignore         # Menyembunyikan .env dari Git
└── README.md          # Dokumentasi proyek
```

---

## 📝 Catatan

- Berkas `.env` (berisi API key) **tidak boleh** diunggah ke GitHub.
- Jika muncul error nama model, ganti nilai `MODEL_AI` di `qiraah_config.py`,
  misalnya `openai/gpt-oss-20b` (daftar: https://console.groq.com/docs/models).
- Versi web mengambil font & pustaka tampilan dari internet (CDN), pastikan
  perangkat terhubung internet saat dijalankan.

---

_Semoga bermanfaat dan menjadi ladang ilmu._ 🤲
