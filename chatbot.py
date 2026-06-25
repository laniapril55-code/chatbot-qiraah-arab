"""
Ustaz Qari' - Chatbot Latihan Membaca Teks Arab (Qira'ah) | VERSI TERMINAL
==============================================================================
Proyek UAS - Program Studi Pendidikan Bahasa Arab.

Pembimbing membaca (qira'ah) teks Arab untuk pemula. Dijalankan di terminal dan
terhubung ke layanan AI Groq. Watak tutor & daftar aktivitas diatur di
qiraah_config.py.

Cara pakai:  python chatbot.py
"""

import os
import sys

# Cek dulu kelengkapan library.
try:
    import requests
    from dotenv import load_dotenv
    from rich.console import Console
    from rich.panel import Panel
    from rich.markdown import Markdown
except ImportError:
    print("Sebagian library belum terpasang.")
    print("Jalankan dulu:  pip install -r requirements.txt")
    sys.exit(1)

from qiraah_config import BOT_PERSONA, READING_MENU, GROQ_URL, MODEL_AI

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
con = Console()


def ask_ai(percakapan):
    """Meneruskan percakapan ke Groq dan mengembalikan teks jawaban."""
    header = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    body = {"model": MODEL_AI, "messages": percakapan, "temperature": 0.6}
    try:
        resp = requests.post(GROQ_URL, headers=header, json=body, timeout=60)
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]
    except requests.exceptions.HTTPError:
        return f"[Maaf, server API bermasalah (kode {resp.status_code}). Cek API key/model.]"
    except requests.exceptions.RequestException:
        return "[Maaf, koneksi ke API gagal. Coba lagi sebentar.]"


def show_welcome():
    """Salam pembuka dari Ustaz Qari'."""
    con.print(
        Panel.fit(
            "[bold blue]بِسْمِ اللهِ، هَيَّا نَقْرَأْ![/bold blue]\n\n"
            "Saya [bold]Ustaz Qari'[/bold], pendamping [bold]membaca teks bahasa Arab[/bold] "
            "untuk pemula.\nKita baca pelan-pelan sampai paham, ya!",
            title="📖  Ustaz Qari'",
            border_style="blue",
        )
    )


def show_menu():
    """Menampilkan daftar aktivitas dan mengembalikan nomor pilihan."""
    con.print("\n[bold cyan]Pilih aktivitas membaca:[/bold cyan]")
    for n, item in enumerate(READING_MENU, start=1):
        con.print(f"  [bold]{n}[/bold]. {item['icon']}  {item['label']}")
    con.print(f"  [bold]{len(READING_MENU) + 1}[/bold]. 🚪 Keluar")
    return con.input("[yellow]Masukkan nomor: [/yellow]").strip()


def open_activity(posisi):
    """Menjalankan satu aktivitas. Mengembalikan 'menu' atau 'keluar'."""
    item = READING_MENU[posisi]
    con.print(Panel(item["intro"], title=f"Aktivitas: {item['label']}", border_style="cyan"))
    con.print("[dim](ketik 'menu' untuk ganti aktivitas, 'keluar' untuk berhenti)[/dim]\n")

    percakapan = [{"role": "system", "content": BOT_PERSONA + "\n" + item["brief"]}]
    while True:
        masukan = con.input("[bold blue]Kamu:[/bold blue] ").strip()
        if masukan.lower() in ("keluar", "exit", "quit"):
            return "keluar"
        if masukan.lower() in ("menu", "/menu"):
            return "menu"
        if not masukan:
            continue

        percakapan.append({"role": "user", "content": masukan})
        with con.status("[blue]Ustaz Qari' sedang membaca dan menyiapkan jawaban...[/blue]"):
            jawaban = ask_ai(percakapan)
        percakapan.append({"role": "assistant", "content": jawaban})
        con.print(Panel(Markdown(jawaban), title="🧑‍🏫  Ustaz Qari'", border_style="blue"))


def start():
    show_welcome()

    if not api_key:
        con.print(
            Panel(
                "[red]GROQ_API_KEY belum diisi.[/red]\n\n"
                "Caranya:\n"
                "1. Salin [bold].env.example[/bold] menjadi [bold].env[/bold]\n"
                "2. Isi GROQ_API_KEY (gratis: https://console.groq.com/keys)\n"
                "3. Jalankan ulang: [bold]python chatbot.py[/bold]",
                title="Perlu Setup",
                border_style="red",
            )
        )
        return

    kode_keluar = str(len(READING_MENU) + 1)
    while True:
        dipilih = show_menu()
        if dipilih == kode_keluar or dipilih.lower() in ("keluar", "exit", "quit"):
            break
        if dipilih.isdigit() and 1 <= int(dipilih) <= len(READING_MENU):
            if open_activity(int(dipilih) - 1) == "keluar":
                break
        else:
            con.print("[red]Nomor tidak ada. Silakan ulangi.[/red]")

    con.print("\n[bold blue]وَفَّقَكِ اللهُ![/bold blue] Sampai jumpa, semangat membaca! 👋")


if __name__ == "__main__":
    try:
        start()
    except (KeyboardInterrupt, EOFError):
        con.print("\n[dim]Keluar. Sampai jumpa![/dim]")
