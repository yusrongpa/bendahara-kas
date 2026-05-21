import flet as ft
import sqlite3
from datetime import datetime

# ==========================================
# 1. FUNGSI DATABASE & AUTO-MIGRASI DATA
# ==========================================
def inisialisasi_db():
    conn = sqlite3.connect("kas_tahlil.db")
    cursor = conn.cursor()
    # Tabel Uang Kas Mingguan
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pembayaran (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            nominal INTEGER NOT NULL,
            tanggal TEXT NOT NULL
        )
    """)
    # Tabel Arisan
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS arisan (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            tanggal_dapat TEXT NOT NULL
        )
    """)
    # TABEL BARU: Khusus Amal
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS amal (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nominal INTEGER NOT NULL,
            tanggal TEXT NOT NULL
        )
    """)
    
    try:
        cursor.execute("ALTER TABLE arisan ADD COLUMN nominal INTEGER DEFAULT 300000")
    except sqlite3.OperationalError:
        pass
        
    conn.commit()
    conn.close()
    
    migrasi_data_pertemuan_sebelumnya()

def migrasi_data_pertemuan_sebelumnya():
    data_lama = [
        ("Bapak Darwin (KB-02)", 10000, "2026-04-19 20:00"),
        ("Bapak Darwin (KB-02)", 10000, "2026-04-26 20:00"),
        ("Bapak Darwin (KB-02)", 10000, "2026-05-03 20:00"),
        ("Bapak Darwin (KB-02)", 10000, "2026-05-10 20:00"),
        ("Bapak Darwin (KB-02)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Djalaludin (KK-26)", 40000, "2026-04-26 20:00"),
        
        ("Bapak Hanafi (KA-21)", 10000, "2026-04-19 20:00"),
        ("Bapak Hanafi (KA-21)", 20000, "2026-04-26 20:00"),
        ("Bapak Hanafi (KA-21)", 10000, "2026-05-10 20:00"),
        ("Bapak Hanafi (KA-21)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Imam Thurmudzi (KQ-11)", 50000, "2026-05-10 20:00"),
        ("Bapak Imam Thurmudzi (KQ-11)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Miftah (KA-17)", 10000, "2026-05-03 20:00"),
        ("Bapak Miftah (KA-17)", 10000, "2026-05-10 20:00"),
        ("Bapak Miftah (KA-17)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Eko Priyono (KN-11)", 20000, "2026-04-26 20:00"),
        ("Bapak Eko Priyono (KN-11)", 10000, "2026-05-03 20:00"),
        ("Bapak Eko Priyono (KN-11)", 20000, "2026-05-17 20:00"),
        
        ("Bapak Muchoir Zain (KE-15)", 10000, "2026-04-19 20:00"),
        ("Bapak Muchoir Zain (KE-15)", 10000, "2026-04-26 20:00"),
        ("Bapak Muchoir Zain (KE-15)", 10000, "2026-05-03 20:00"),
        ("Bapak Muchoir Zain (KE-15)", 10000, "2026-05-10 20:00"),
        ("Bapak Muchoir Zain (KE-15)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Suparlan (II-39)", 10000, "2026-04-19 20:00"),
        ("Bapak Suparlan (II-39)", 10000, "2026-04-26 20:00"),
        ("Bapak Suparlan (II-39)", 10000, "2026-05-03 20:00"),
        ("Bapak Suparlan (II-39)", 10000, "2026-05-10 20:00"),
        ("Bapak Suparlan (II-39)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Surya (KD-02)", 30000, "2026-04-26 20:00"),
        ("Bapak Surya (KD-02)", 20000, "2026-05-10 20:00"),
        
        ("Bapak Sugianto (KI-19)", 20000, "2026-04-19 20:00"),
        ("Bapak Sugianto (KI-19)", 10000, "2026-04-26 20:00"),
        ("Bapak Sugianto (KI-19)", 20000, "2026-05-10 20:00"),
        ("Bapak Sugianto (KI-19)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Miftahul Waris (DF-15)", 10000, "2026-04-19 20:00"),
        ("Bapak Miftahul Waris (DF-15)", 10000, "2026-04-26 20:00"),
        ("Bapak Miftahul Waris (DF-15)", 20000, "2026-05-03 20:00"),
        ("Bapak Miftahul Waris (DF-15)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Tjipto Utomo (KK-01)", 10000, "2026-04-19 20:00"),
        ("Bapak Tjipto Utomo (KK-01)", 50000, "2026-05-10 20:00"),
        
        ("Bapak H.M. Sarosa (KB-05)", 50000, "2026-04-19 20:00"),
        ("Bapak H.M. Sarosa (KB-05)", 20000, "2026-05-10 20:00"),
        
        ("Bapak Nuri Suba'di (I-25)", 10000, "2026-04-26 20:00"),
        ("Bapak Nuri Suba'di (I-25)", 20000, "2026-05-03 20:00"),
        ("Bapak Nuri Suba'di (I-25)", 10000, "2026-05-10 20:00"),
        ("Bapak Nuri Suba'di (I-25)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Ali Musyafak (KE-03)", 50000, "2026-04-26 20:00"),
        
        ("Bapak Herman (FB-23)", 30000, "2026-05-03 20:00"),
        ("Bapak Herman (FB-23)", 10000, "2026-05-10 20:00"),
        
        ("Abah Imam Mochtar (HD-28)", 10000, "2026-04-26 20:00"),
        ("Abah Imam Mochtar (HD-28)", 10000, "2026-05-10 20:00"),
        ("Abah Imam Mochtar (HD-28)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Saji (DG-30)", 10000, "2026-04-19 20:00"),
        ("Bapak Saji (DG-30)", 10000, "2026-04-26 20:00"),
        ("Bapak Saji (DG-30)", 10000, "2026-05-03 20:00"),
        ("Bapak Saji (DG-30)", 10000, "2026-05-10 20:00"),
        ("Bapak Saji (DG-30)", 20000, "2026-05-17 20:00"),
        
        ("Bapak Subari (CA-35)", 20000, "2026-04-19 20:00"),
        ("Bapak Subari (CA-35)", 10000, "2026-04-26 20:00"),
        ("Bapak Subari (CA-35)", 30000, "2026-05-17 20:00"),
        
        ("Bapak Imam Saukani (KF-04)", 10000, "2026-04-19 20:00"),
        ("Bapak Imam Saukani (KF-04)", 10000, "2026-05-03 20:00"),
        ("Bapak Imam Saukani (KF-04)", 10000, "2026-05-10 20:00"),
        ("Bapak Imam Saukani (KF-04)", 20000, "2026-05-17 20:00"),
        
        ("Bapak Yusron (IC-21)", 10000, "2026-04-19 20:00"),
        ("Bapak Yusron (IC-21)", 20000, "2026-05-03 20:00"),
        ("Bapak Yusron (IC-21)", 30000, "2026-05-17 20:00"),
        
        ("Bapak Andi Batik (KE-05)", 10000, "2026-04-19 20:00"),
        ("Bapak Andi Batik (KE-05)", 10000, "2026-04-26 20:00"),
        ("Bapak Andi Batik (KE-05)", 20000, "2026-05-10 20:00"),
        ("Bapak Andi Batik (KE-05)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Suroso (KB-33)", 10000, "2026-04-19 20:00"),
        ("Bapak Suroso (KB-33)", 10000, "2026-04-26 20:00"),
        ("Bapak Suroso (KB-33)", 30000, "2026-05-17 20:00"),
        
        ("Bapak Imam Hefni (ID-17)", 10000, "2026-04-19 20:00"),
        ("Bapak Imam Hefni (ID-17)", 10000, "2026-04-26 20:00"),
        ("Bapak Imam Hefni (ID-17)", 10000, "2026-05-03 20:00"),
        ("Bapak Imam Hefni (ID-17)", 10000, "2026-05-10 20:00"),
        ("Bapak Imam Hefni (ID-17)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Joko (DF-13)", 10000, "2026-04-19 20:00"),
        ("Bapak Joko (DF-13)", 10000, "2026-04-26 20:00"),
        ("Bapak Joko (DF-13)", 10000, "2026-05-03 20:00"),
        ("Bapak Joko (DF-13)", 10000, "2026-05-10 20:00"),
        
        ("Bapak Sutarjo (KF-01)", 10000, "2026-04-19 20:00"),
        ("Bapak Sutarjo (KF-01)", 10000, "2026-04-26 20:00"),
        ("Bapak Sutarjo (KF-01)", 10000, "2026-05-03 20:00"),
        ("Bapak Sutarjo (KF-01)", 10000, "2026-05-10 20:00"),
        ("Bapak Sutarjo (KF-01)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Andafit/ Dani (KA-15)", 10000, "2026-04-19 20:00"),
        ("Bapak Andafit/ Dani (KA-15)", 10000, "2026-04-26 20:00"),
        ("Bapak Andafit/ Dani (KA-15)", 10000, "2026-05-03 20:00"),
        ("Bapak Andafit/ Dani (KA-15)", 20000, "2026-05-10 20:00"),
        ("Bapak Andafit/ Dani (KA-15)", 20000, "2026-05-17 20:00"),
        
        ("Bapak Sumaryono (FA-15)", 50000, "2026-05-10 20:00"),
        ("Bapak Sumaryono (FA-15)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Ferry (L-25)", 10000, "2026-04-26 20:00"),
        ("Bapak Ferry (L-25)", 10000, "2026-05-03 20:00"),
        ("Bapak Ferry (L-25)", 10000, "2026-05-10 20:00"),
        
        ("Bapak Suwono (KA-11)", 30000, "2026-04-19 20:00"),
        ("Bapak Suwono (KA-11)", 10000, "2026-04-26 20:00"),
        ("Bapak Suwono (KA-11)", 20000, "2026-05-10 20:00"),
        ("Bapak Suwono (KA-11)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Iman (L-5)", 10000, "2026-04-19 20:00"),
        ("Bapak Iman (L-5)", 10000, "2026-04-26 20:00"),
        ("Bapak Iman (L-5)", 10000, "2026-05-03 20:00"),
        ("Bapak Iman (L-5)", 10000, "2026-05-10 20:00"),
        ("Bapak Iman (L-5)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Sugeng (FH-19)", 10000, "2026-04-26 20:00"),
        ("Bapak Sugeng (FH-19)", 10000, "2026-05-03 20:00"),
        ("Bapak Sugeng (FH-19)", 10000, "2026-05-10 20:00"),
        ("Bapak Sugeng (FH-19)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Nuryanto (KB-03)", 15000, "2026-04-19 20:00"),
        ("Bapak Nuryanto (KB-03)", 20000, "2026-05-10 20:00"),
        ("Bapak Nuryanto (KB-03)", 15000, "2026-05-17 20:00"),
        
        ("Bapak Sutojo (OE-05)", 20000, "2026-05-10 20:00"),
        
        ("Bapak Pandu (HN-27)", 100000, "2026-04-19 20:00"),
        ("Bapak Pandu (HN-27)", 100000, "2026-04-26 20:00"),
        
        ("Bapak Hery Irianto (A-58)", 10000, "2026-04-26 20:00"),
        ("Bapak Hery Irianto (A-58)", 10000, "2026-05-03 20:00"),
        ("Bapak Hery Irianto (A-58)", 20000, "2026-05-17 20:00"),
        
        ("Bapak Sulthon M. (BA-16a)", 10000, "2026-04-26 20:00"),
        ("Bapak Sulthon M. (BA-16a)", 10000, "2026-05-03 20:00"),
        ("Bapak Sulthon M. (BA-16a)", 10000, "2026-05-10 20:00"),
        ("Bapak Sulthon M. (BA-16a)", 10000, "2026-05-17 20:00"),
        
        ("Bapak Agus Heri W. (FG-05)", 10000, "2026-05-03 20:00"),
        ("Bapak Agus Heri W. (FG-05)", 50000, "2026-05-17 20:00"),
        
        ("Bapak Dedi (FH-27)", 20000, "2026-04-19 20:00"),
        ("Bapak Dedi (FH-27)", 10000, "2026-04-26 20:00"),
        ("Bapak Dedi (FH-27)", 10000, "2026-05-10 20:00"),
        
        ("Bapak Mahmud Rifangi (A12-2)", 50000, "2026-05-03 20:00"),
    ]
    
    conn = sqlite3.connect("kas_tahlil.db")
    cursor = conn.cursor()
    
    for nama, nominal, tanggal in data_lama:
        cursor.execute("SELECT id FROM pembayaran WHERE nama=? AND nominal=? AND tanggal=?", (nama, nominal, tanggal))
        if not cursor.fetchone():
            cursor.execute("INSERT INTO pembayaran (nama, nominal, tanggal) VALUES (?, ?, ?)", (nama, nominal, tanggal))
            
    conn.commit()
    conn.close()

def simpan_ke_db(nama, nominal):
    conn = sqlite3.connect("kas_tahlil.db")
    cursor = conn.cursor()
    tanggal_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M")
    cursor.execute(
        "INSERT INTO pembayaran (nama, nominal, tanggal) VALUES (?, ?, ?)",
        (nama, nominal, tanggal_sekarang)
    )
    conn.commit()
    conn.close()

def simpan_arisan_ke_db(nama, tanggal, nominal=300000):
    conn = sqlite3.connect("kas_tahlil.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO arisan (nama, tanggal_dapat, nominal) VALUES (?, ?, ?)",
        (nama, f"{tanggal} BARU", nominal)
    )
    conn.commit()
    conn.close()

# FUNGSI BARU: Simpan Data Amal
def simpan_amal_ke_db(nominal):
    conn = sqlite3.connect("kas_tahlil.db")
    cursor = conn.cursor()
    tanggal_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M")
    cursor.execute(
        "INSERT INTO amal (nominal, tanggal) VALUES (?, ?)",
        (nominal, tanggal_sekarang)
    )
    conn.commit()
    conn.close()

def ambil_riwayat_db(nama_filter=None):
    conn = sqlite3.connect("kas_tahlil.db")
    cursor = conn.cursor()
    if nama_filter:
        nama_inti = nama_filter.split("(")[0].strip() if "(" in nama_filter else nama_filter.strip()
        nama_clean = f"%{nama_inti}%"
        cursor.execute(
            "SELECT id, nama, nominal, tanggal FROM pembayaran WHERE nama LIKE ? ORDER BY tanggal ASC, id ASC", 
            (nama_clean,)
        )
    else:
        cursor.execute("SELECT id, nama, nominal, tanggal FROM pembayaran ORDER BY tanggal ASC, id ASC LIMIT 200")
    data = cursor.fetchall()
    conn.close()
    return data

def ambil_data_arisan_db():
    conn = sqlite3.connect("kas_tahlil.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, nama, tanggal_dapat, nominal FROM arisan ORDER BY tanggal_dapat ASC")
    data = cursor.fetchall()
    conn.close()
    return data

# FUNGSI BARU: Ambil Riwayat Amal
def ambil_data_amal_db():
    conn = sqlite3.connect("kas_tahlil.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, nominal, tanggal FROM amal ORDER BY tanggal ASC")
    data = cursor.fetchall()
    conn.close()
    return data

def hapus_dari_db(id_transaksi):
    conn = sqlite3.connect("kas_tahlil.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM pembayaran WHERE id = ?", (id_transaksi,))
    conn.commit()
    conn.close()

def hapus_arisan_dari_db(id_arisan):
    conn = sqlite3.connect("kas_tahlil.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM arisan WHERE id = ?", (id_arisan,))
    conn.commit()
    conn.close()

# FUNGSI BARU: Hapus Data Amal
def hapus_amal_dari_db(id_amal):
    conn = sqlite3.connect("kas_tahlil.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM amal WHERE id = ?", (id_amal,))
    conn.commit()
    conn.close()

def ambil_total_kas_hari_ini():
    conn = sqlite3.connect("kas_tahlil.db")
    cursor = conn.cursor()
    hari_ini = datetime.now().strftime("%Y-%m-%d")
    cursor.execute("SELECT SUM(nominal) FROM pembayaran WHERE tanggal LIKE ?", (f"{hari_ini}%",))
    total = cursor.fetchone()[0]
    conn.close()
    return total if total else 0

# FUNGSI BARU: Hitung Total Amal Hari Ini
def ambil_total_amal_hari_ini():
    conn = sqlite3.connect("kas_tahlil.db")
    cursor = conn.cursor()
    hari_ini = datetime.now().strftime("%Y-%m-%d")
    cursor.execute("SELECT SUM(nominal) FROM amal WHERE tanggal LIKE ?", (f"{hari_ini}%",))
    total = cursor.fetchone()[0]
    conn.close()
    return total if total else 0


# ==========================================
# 2. APLIKASI UTAMA FLET
# ==========================================
def main(page: ft.Page):
    page.theme_mode = ft.ThemeMode.LIGHT
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.title = "Aplikasi Kas Tahlil GPA Raya"
    page.scroll = ft.ScrollMode.AUTO      
    page.bgcolor = "#F4F7F5" 
    
    inisialisasi_db()
    
    PIN_BENDAHARA = "1234"
    SALDO_KAS_DASAR = 5727000  
    
    hari_list = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
    bulan_list = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
    now = datetime.now()
    string_tanggal = f"{hari_list[now.weekday()]}, {now.day} {bulan_list[now.month - 1]} {now.year}"
    tanggal_hari_ini_iso = now.strftime("%Y-%m-%d") 
    
    jamaah_raw = [
        "Abah Imam Mochtar (HD-28)", "Bapak Agus Heri W. (FG-05)", "Bapak Ali Musyafak (KE-03)",
        "Bapak Aman HS (KK-10)", "Bapak Andi Batik (KE-05)", "Bapak Andafit/ Dani (KA-15)", 
        "Bapak Darwin (KB-02)", "Bapak Dartok (K-35)", "Bapak Dedi (FH-27)", 
        "Bapak Djalaludin (KK-26)", "Bapak Eko Hari Wahyudi (KP-22)", 
        "Bapak Eko Priyono (KN-11)", "Bapak Ferry (L-25)", "Bapak Gus Idris Hisbullah Husen", 
        "Bapak H.M. Sarosa (KB-05)", "Bapak Hanafi (KA-21)", "Bapak Herman (FB-23)", 
        "Bapak Hery Irianto (A-58)", "Bapak Imam Hefni (ID-17)", "Bapak Imam Saukani (KF-04)", 
        "Bapak Imam Thurmudzi (KQ-11)", "Bapak Iman (L-5)", "Bapak Joko (DF-13)", 
        "Bapak Mahmud Rifangi (A12-2)", "Bapak Miftah (KA-17)", "Bapak Miftahul Waris (DF-15)", 
        "Bapak Muchoir Zain (KE-15)", "Bapak Nuri Suba'di (I-25)", "Bapak Nuryanto (KB-03)", 
        "Bapak Pandu (HN-27)", "Bapak Saji (DG-30)", "Bapak Samsuki (KE-14)", 
        "Bapak Subari (CA-35)", "Bapak Sugeng (FH-19)", "Bapak Sugianto (KI-19)", 
        "Bapak Sulthon M. (BA-16a)", "Bapak Sumaryono (FA-15)", "Bapak Suparlan (II-39)", 
        "Bapak Suroso (KB-33)", "Bapak Surya (KD-02)", "Bapak Sutojo (OE-05)", 
        "Bapak Sutarjo (KF-01)", "Bapak Suwono (KA-11)", "Bapak Syaifur Rahman (D-27/28)", 
        "Bapak Tjipto Utomo (KK-01)", "Bapak Yusron (IC-21)"
    ]
    jamaah_sorted = sorted([name.strip() for name in jamaah_raw])

    # --- KOMPONEN INPUT BENDAHARA ---
    dropdown_nama = ft.Dropdown(
        label="Pilih Nama Jamaah Tahlil", width=350, border_color="#0F5132",
        options=[ft.DropdownOption(nama) for nama in jamaah_sorted]
    )
    
    dropdown_iuran = ft.Dropdown(
        label="Pilih Nominal Iuran", width=350, value="10000", border_color="#0F5132",
        options=[ft.DropdownOption(str(x)) for x in [10000, 20000, 30000, 40000, 50000, 60000, 70000]]
    )
    text_status = ft.Text(value="", size=14, weight=ft.FontWeight.BOLD)
    
    dropdown_nama_arisan = ft.Dropdown(
        label="Pilih Penerima Arisan Baru", width=350, border_color="#198754",
        options=[] 
    )
    info_tanggal_kunci = ft.Text(value=f"Tanggal Hari Ini: {string_tanggal}", size=13, weight=ft.FontWeight.BOLD, color="#198754")
    text_status_arisan = ft.Text(value="", size=14, weight=ft.FontWeight.BOLD)

    # KOMPONEN BARU: Input Dropdown Amal
    dropdown_nominal_amal = ft.Dropdown(
        label="Pilih Nominal Amal Jariyah", width=350, value="500", border_color="#7A1 CAC",
        options=[ft.DropdownOption(str(x)) for x in [500, 1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000, 15000, 20000, 25000, 30000, 40000, 50000]]
    )
    text_status_amal = ft.Text(value="", size=14, weight=ft.FontWeight.BOLD)

    # --- INFORMASI KAS & SALDO ---
    text_pendapatan_bendahara = ft.Text(value="Kas Masuk Hari Ini:\nRp 0", size=13, weight=ft.FontWeight.BOLD, color="#0F5132", text_align=ft.TextAlign.CENTER)
    text_saldo_bendahara = ft.Text(value="Saldo Akhir Kas Tahlil:\nRp 5,727,000", size=13, weight=ft.FontWeight.BOLD, color="#0A4D68", text_align=ft.TextAlign.CENTER)

    text_pendapatan_jamaah = ft.Text(value="Kas Masuk Hari Ini:\nRp 0", size=14, weight=ft.FontWeight.BOLD, color="#0F5132", text_align=ft.TextAlign.CENTER)
    text_saldo_jamaah = ft.Text(value="Saldo Akhir Kas Tahlil:\nRp 5,727,000", size=14, weight=ft.FontWeight.BOLD, color="#0A4D68", text_align=ft.TextAlign.CENTER)

    row_info_bendahara = ft.Row([
        ft.Container(content=text_pendapatan_bendahara, bgcolor="#E8F5E9", padding=10, border_radius=8, expand=True, alignment=ft.alignment.Alignment(0, 0)),
        ft.Container(content=text_saldo_bendahara, bgcolor="#E1F5FE", padding=10, border_radius=8, expand=True, alignment=ft.alignment.Alignment(0, 0))
    ], alignment=ft.MainAxisAlignment.CENTER, spacing=10, width=350)

    row_info_jamaah = ft.Row([
        ft.Container(content=text_pendapatan_jamaah, bgcolor="#E8F5E9", padding=12, border_radius=8, expand=True, alignment=ft.alignment.Alignment(0, 0)),
        ft.Container(content=text_saldo_jamaah, bgcolor="#E1F5FE", padding=12, border_radius=8, expand=True, alignment=ft.alignment.Alignment(0, 0))
    ], alignment=ft.MainAxisAlignment.CENTER, spacing=10, width=580)

    def filter_kas_jamaah(e):
        perbarui_tabel_ui(mode="jamaah", nama_filter=dropdown_cari_jamaah.value)
        page.update()

    def reset_filter_jamaah(e):
        dropdown_cari_jamaah.value = None
        perbarui_tabel_ui(mode="jamaah", nama_filter=None)
        page.update()

    dropdown_cari_jamaah = ft.Dropdown(
        label="Cek Riwayat Pembayaran Anda", width=300, border_color="#0F5132",
        options=[ft.DropdownOption(nama) for nama in jamaah_sorted],
        on_select=filter_kas_jamaah
    )
    
    btn_reset_cari = ft.FilledButton(
        content=ft.Text("Reset", color="white", size=14),
        style=ft.ButtonStyle(bgcolor="#A30000", shape=ft.RoundedRectangleBorder(radius=5)),
        width=90, height=48,
        on_click=reset_filter_jamaah
    )

    # --- TABEL LAYOUT ---
    tabel_bendahara = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("No.", weight=ft.FontWeight.BOLD, size=15)),
            ft.DataColumn(ft.Text("Nama", weight=ft.FontWeight.BOLD, size=15)), 
            ft.DataColumn(ft.Text("Nominal", weight=ft.FontWeight.BOLD, size=15)), 
            ft.DataColumn(ft.Text("Waktu", weight=ft.FontWeight.BOLD, size=15)), 
            ft.DataColumn(ft.Text("Aksi", weight=ft.FontWeight.BOLD, size=15))
        ], rows=[]
    )

    tabel_arisan_bendahara = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("No.", weight=ft.FontWeight.BOLD, size=15)),
            ft.DataColumn(ft.Text("Nama Jamaah", weight=ft.FontWeight.BOLD, size=15)), 
            ft.DataColumn(ft.Text("Nominal", weight=ft.FontWeight.BOLD, size=15)), 
            ft.DataColumn(ft.Text("Tanggal", weight=ft.FontWeight.BOLD, size=15)),
            ft.DataColumn(ft.Text("Aksi", weight=ft.FontWeight.BOLD, size=15))
        ], rows=[]
    )

    # TABEL BARU: Tabel Amal di Halaman Bendahara
    tabel_amal_bendahara = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("No.", weight=ft.FontWeight.BOLD, size=15)),
            ft.DataColumn(ft.Text("Nominal Amal", weight=ft.FontWeight.BOLD, size=15)), 
            ft.DataColumn(ft.Text("Waktu", weight=ft.FontWeight.BOLD, size=15)), 
            ft.DataColumn(ft.Text("Aksi", weight=ft.FontWeight.BOLD, size=15))
        ], rows=[]
    )
    
    tabel_jamaah = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("No.", weight=ft.FontWeight.BOLD, size=16)),
            ft.DataColumn(ft.Text("Nama Jamaah", weight=ft.FontWeight.BOLD, size=16)), 
            ft.DataColumn(ft.Text("Nominal", weight=ft.FontWeight.BOLD, size=16)), 
            ft.DataColumn(ft.Text("Waktu", weight=ft.FontWeight.BOLD, size=16))
        ], rows=[]
    )

    tabel_arisan = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("No.", weight=ft.FontWeight.BOLD, size=16)),
            ft.DataColumn(ft.Text("Nama Jamaah", weight=ft.FontWeight.BOLD, size=16)), 
            ft.DataColumn(ft.Text("Nominal", weight=ft.FontWeight.BOLD, size=16)), 
            ft.DataColumn(ft.Text("Tanggal Menerima", weight=ft.FontWeight.BOLD, size=16))
        ], rows=[]
    )

    def perbarui_pilihan_arisan_ui():
        data_arisan_db = ambil_data_arisan_db()
        nama_sudah_dapat = set([baris[1] for baris in data_arisan_db])
        pilihan_baru = []
        for nama in jamaah_sorted:
            if nama not in nama_sudah_dapat:
                pilihan_baru.append(ft.DropdownOption(nama))
        dropdown_nama_arisan.options = pilihan_baru
        if len(pilihan_baru) == 0:
            dropdown_nama_arisan.label = "Semua jamaah sudah menerima arisan!"
        else:
            dropdown_nama_arisan.label = "Pilih Penerima Arisan Baru"

    def format_ke_tanggal_saja(string_waktu_raw):
        try:
            bagian_tanggal = string_waktu_raw.split(" ")[0]
            dt = datetime.strptime(bagian_tanggal, "%Y-%m-%d")
            return f"{dt.day} {bulan_list[dt.month - 1]} {dt.year}"
        except:
            return string_waktu_raw 

    def perbarui_tabel_ui(mode="bendahara", nama_filter=None):
        total_kas_hari_ini = ambil_total_kas_hari_ini()
        total_amal_hari_ini = ambil_total_amal_hari_ini()
        
        # PERBAIKAN FORMULA SALDO: Ditambahkan total_amal_hari_ini
        saldo_akhir_real = SALDO_KAS_DASAR + total_kas_hari_ini + total_amal_hari_ini
        pemasukan_hari_ini = total_kas_hari_ini + total_amal_hari_ini

        text_pendapatan_bendahara.value = f"Pemasukan Hari Ini:\nRp {pemasukan_hari_ini:,}"
        text_saldo_bendahara.value = f"Saldo Akhir Kas Tahlil:\nRp {saldo_akhir_real:,}"
        
        text_pendapatan_jamaah.value = f"Pemasukan Hari Ini:\nRp {pemasukan_hari_ini:,}"
        text_saldo_jamaah.value = f"Saldo Akhir Kas Tahlil:\nRp {saldo_akhir_real:,}"

        if mode == "bendahara":
            # 1. Tabel Kas Mingguan
            data_log = ambil_riwayat_db()
            tabel_bendahara.rows.clear()
            for idx, baris in enumerate(data_log, start=1):
                id_transaksi, nama_jamaah, nominal_uang, tgl_raw = baris
                tgl_rapi = format_ke_tanggal_saja(tgl_raw) 
                
                def buat_fungsi_konfirmasi(id_pilih, nama_pilih, nominal_pilih):
                    return lambda e: buka_dialog_konfirmasi(id_pilih, nama_pilih, nominal_pilih)

                tabel_bendahara.rows.append(
                    ft.DataRow(cells=[
                        ft.DataCell(ft.Text(str(idx))),
                        ft.DataCell(ft.Text(nama_jamaah)),
                        ft.DataCell(ft.Text(f"Rp {nominal_uang:,}")),
                        ft.DataCell(ft.Text(tgl_rapi, color="grey")),
                        ft.DataCell(ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, icon_color="red", icon_size=20, on_click=buat_fungsi_konfirmasi(id_transaksi, nama_jamaah, nominal_uang))),
                    ])
                )
                
            # 2. Tabel Arisan
            data_arisan_b = ambil_data_arisan_db()
            tabel_arisan_bendahara.rows.clear()
            for idx, baris in enumerate(data_arisan_b, start=1):
                id_ari, nama_ari, tgl_raw, nominal_ari = baris
                try:
                    tgl_clean = tgl_raw.replace(" BARU", "")
                    dt = datetime.strptime(tgl_clean, "%Y-%m-%d")
                    tgl_rapi_ari = f"{dt.day} {bulan_list[dt.month - 1]} {dt.year}"
                except:
                    tgl_rapi_ari = tgl_raw.replace(" BARU", "")
                
                def buat_fungsi_konfirmasi_arisan(id_pilih_a, nama_pilih_a):
                    return lambda e: buka_dialog_konfirmasi_arisan(id_pilih_a, nama_pilih_a)

                tabel_arisan_bendahara.rows.append(
                    ft.DataRow(cells=[
                        ft.DataCell(ft.Text(str(idx))),
                        ft.DataCell(ft.Text(nama_ari, weight=ft.FontWeight.BOLD)),
                        ft.DataCell(ft.Text(f"Rp {nominal_ari:,}", color="blue")),
                        ft.DataCell(ft.Text(tgl_rapi_ari, color="green")),
                        ft.DataCell(ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, icon_color="red", icon_size=20, on_click=buat_fungsi_konfirmasi_arisan(id_ari, nama_ari))),
                    ])
                )

            # 3. BARU: Render Tabel Riwayat Amal di Bendahara
            data_amal_b = ambil_data_amal_db()
            tabel_amal_bendahara.rows.clear()
            for idx, baris in enumerate(data_amal_b, start=1):
                id_amal, nominal_amal, tgl_raw = baris
                tgl_rapi_amal = format_ke_tanggal_saja(tgl_raw)

                def buat_fungsi_konfirmasi_amal(id_pilih_m, nominal_pilih_m):
                    return lambda e: buka_dialog_konfirmasi_amal(id_pilih_m, nominal_pilih_m)

                tabel_amal_bendahara.rows.append(
                    ft.DataRow(cells=[
                        ft.DataCell(ft.Text(str(idx))),
                        ft.DataCell(ft.Text(f"Rp {nominal_amal:,}", color="#7A1CAC", weight=ft.FontWeight.BOLD)),
                        ft.DataCell(ft.Text(tgl_rapi_amal, color="grey")),
                        ft.DataCell(ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, icon_color="red", icon_size=20, on_click=buat_fungsi_konfirmasi_amal(id_amal, nominal_amal)))
                    ])
                )

        elif mode == "jamaah":
            data_log = ambil_riwayat_db(nama_filter=nama_filter)
            tabel_jamaah.rows.clear()
            for idx, baris in enumerate(data_log, start=1):
                tgl_rapi = format_ke_tanggal_saja(baris[3]) 
                tabel_jamaah.rows.append(
                    ft.DataRow(cells=[
                        ft.DataCell(ft.Text(str(idx), size=16, weight=ft.FontWeight.BOLD)),
                        ft.DataCell(ft.Text(baris[1], size=16)),
                        ft.DataCell(ft.Text(f"Rp {baris[2]:,}", size=16, weight=ft.FontWeight.BOLD)),
                        ft.DataCell(ft.Text(tgl_rapi, size=15, color="#424242")),
                    ])
                )
        elif mode == "arisan":
            data_arisan = ambil_data_arisan_db()
            tabel_arisan.rows.clear()
            for indeks, baris in enumerate(data_arisan, start=1):
                nama_jamaah_ari, tgl_raw_ari, nominal_arisan = baris[1], baris[2], baris[3]
                try:
                    tgl_clean = tgl_raw_ari.replace(" BARU", "")
                    dt = datetime.strptime(tgl_clean, "%Y-%m-%d")
                    tgl_rapi = f"{dt.day} {bulan_list[dt.month - 1]} {dt.year}"
                except:
                    tgl_rapi = tgl_raw_ari.replace(" BARU", "")
                
                tabel_arisan.rows.append(
                    ft.DataRow(cells=[
                        ft.DataCell(ft.Text(str(indeks), size=16, weight=ft.FontWeight.BOLD)),
                        ft.DataCell(ft.Text(nama_jamaah_ari, size=16, weight=ft.FontWeight.BOLD)),
                        ft.DataCell(ft.Text(f"Rp {nominal_arisan:,}", size=16, color="blue", weight=ft.FontWeight.BOLD)),
                        ft.DataCell(ft.Text(tgl_rapi, size=15, color="green")),
                    ])
                )

    # --- POP-UP KONFIRMASI HAPUS KAS ---
    def buka_dialog_konfirmasi(id_target, nama_target, nominal_target):
        def konfirmasi_dan_hapus(e):
            hapus_dari_db(id_target)
            text_status.value = f"✗ DATA DIHAPUS: {nama_target} (Rp {nominal_target:,})"
            text_status.color = "orange"
            dialog_konfirmasi.open = False
            perbarui_tabel_ui(mode="bendahara")
            page.update()

        dialog_konfirmasi = ft.AlertDialog(
            title=ft.Row([ft.Icon(ft.Icons.WARNING_ROUNDED, color="orange"), ft.Text("Konfirmasi Hapus Data")]),
            content=ft.Text(f"Apakah Anda yakin data kas \"{nama_target}\" sebesar Rp {nominal_target:,} ini ingin dihapus?"),
            actions=[ft.TextButton("Batal", on_click=lambda e: setattr(dialog_konfirmasi, 'open', False) or page.update()), ft.FilledButton("Ya, Hapus", bgcolor="red", on_click=konfirmasi_dan_hapus)]
        )
        page.overlay.append(dialog_konfirmasi)
        dialog_konfirmasi.open = True
        page.update()

    # --- POP-UP KONFIRMASI HAPUS ARISAN ---
    def buka_dialog_konfirmasi_arisan(id_target_a, nama_target_a):
        def konfirmasi_dan_hapus_arisan(e):
            hapus_arisan_dari_db(id_target_a)
            text_status_arisan.value = f"✗ ARISAN DIHAPUS: {nama_target_a}"
            text_status_arisan.color = "orange"
            dialog_konfirmasi_a.open = False
            perbarui_pilihan_arisan_ui() 
            perbarui_tabel_ui(mode="bendahara")
            page.update()

        dialog_konfirmasi_a = ft.AlertDialog(
            title=ft.Row([ft.Icon(ft.Icons.WARNING_ROUNDED, color="red"), ft.Text("Hapus Penerima Arisan")]),
            content=ft.Text(f"Apakah Anda yakin ingin membatalkan arisan atas nama \"{nama_target_a}\"?"),
            actions=[ft.TextButton("Batal", on_click=lambda e: setattr(dialog_konfirmasi_a, 'open', False) or page.update()), ft.FilledButton("Ya, Hapus", bgcolor="red", on_click=konfirmasi_dan_hapus_arisan)]
        )
        page.overlay.append(dialog_konfirmasi_a)
        dialog_konfirmasi_a.open = True
        page.update()

    # BARU: Pop-up Konfirmasi Hapus Amal
    def buka_dialog_konfirmasi_amal(id_target_m, nominal_target_m):
        def konfirmasi_dan_hapus_amal(e):
            hapus_amal_dari_db(id_target_m)
            text_status_amal.value = f"✗ AMAL DIHAPUS: Rp {nominal_target_m:,}"
            text_status_amal.color = "orange"
            dialog_konfirmasi_m.open = False
            perbarui_tabel_ui(mode="bendahara")
            page.update()

        dialog_konfirmasi_m = ft.AlertDialog(
            title=ft.Row([ft.Icon(ft.Icons.WARNING_ROUNDED, color="red"), ft.Text("Hapus Data Amal")]),
            content=ft.Text(f"Apakah Anda yakin ingin menghapus catatan amal sebesar Rp {nominal_target_m:,}?"),
            actions=[ft.TextButton("Batal", on_click=lambda e: setattr(dialog_konfirmasi_m, 'open', False) or page.update()), ft.FilledButton("Ya, Hapus", bgcolor="red", on_click=konfirmasi_dan_hapus_amal)]
        )
        page.overlay.append(dialog_konfirmasi_m)
        dialog_konfirmasi_m.open = True
        page.update()

    # --- NAVIGASI LOGIC ---
    def buka_menu_utama(e=None):
        page.controls.clear()
        page.add(view_menu_utama)
        page.update()

    def buka_halaman_jamaah(e):
        page.controls.clear()
        dropdown_cari_jamaah.value = None 
        perbarui_tabel_ui(mode="jamaah", nama_filter=None)
        perbarui_tabel_ui(mode="arisan") 
        tampilkan_sub_info("kas") 
        page.add(view_halaman_jamaah)
        page.update()

    def verifikasi_pin_bendahara(e):
        if input_pin.value == PIN_BENDAHARA:
            input_pin.value = ""
            text_error_pin.value = ""
            page.controls.clear()
            perbarui_tabel_ui(mode="bendahara")
            perbarui_pilihan_arisan_ui() 
            page.add(view_halaman_bendahara)
        else:
            text_error_pin.value = "PIN Salah! Akses ditolak."
        page.update()

    def simpan_klik(e):
        if not dropdown_nama.value:
            text_status.value = "Silakan pilih nama jamaah!"
            text_status.color = "red"
        else:
            simpan_ke_db(dropdown_nama.value, int(dropdown_iuran.value))
            text_status.value = f"✓ BERHASIL DISIMPAN: {dropdown_nama.value}"
            text_status.color = "green"
            dropdown_nama.value = None
            perbarui_tabel_ui(mode="bendahara")
        page.update()

    def simpan_arisan_klik(e):
        if not dropdown_nama_arisan.value:
            text_status_arisan.value = "Silakan pilih nama jamaah penerima arisan!"
            text_status_arisan.color = "red"
        else:
            simpan_arisan_ke_db(dropdown_nama_arisan.value, tanggal_hari_ini_iso, 300000)
            text_status_arisan.value = f"✓ ARISAN DISIMPAN: {dropdown_nama_arisan.value}"
            text_status_arisan.color = "green"
            dropdown_nama_arisan.value = None
            perbarui_pilihan_arisan_ui() 
            perbarui_tabel_ui(mode="bendahara") 
        page.update()

    # BARU: Logic Klik Simpan Amal
    def simpan_amal_klik(e):
        nominal_dipilih = int(dropdown_nominal_amal.value)
        simpan_amal_ke_db(nominal_dipilih)
        text_status_amal.value = f"✓ AMAL BERHASIL MASUK: Rp {nominal_dipilih:,}"
        text_status_amal.color = "purple"
        perbarui_tabel_ui(mode="bendahara")
        page.update()

    # ==========================================
    # 3. LAYOUT VIEW SCREEN
    # ==========================================

    # --- VIEW: MENU UTAMA ---
    input_pin = ft.TextField(label="Masukkan PIN Bendahara", password=True, width=200, border_color="#0F5132")
    text_error_pin = ft.Text(value="", color="red", size=12, weight=ft.FontWeight.BOLD)
    btn_masuk_pin = ft.FilledButton(content=ft.Text("Masuk", color="white"), style=ft.ButtonStyle(bgcolor="#0F5132", shape=ft.RoundedRectangleBorder(radius=5)), width=110, height=45, on_click=verifikasi_pin_bendahara)
    container_pin = ft.Column([input_pin, btn_masuk_pin, text_error_pin], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    container_pin.visible = False

    btn_menu_bendahara = ft.FilledButton(content=ft.Text("Bendahara Tahlil (Input Data)", color="white"), style=ft.ButtonStyle(bgcolor="#0F5132", shape=ft.RoundedRectangleBorder(radius=8)), width=350, height=50, on_click=lambda e: setattr(container_pin, 'visible', True) or page.update())
    btn_menu_jamaah = ft.FilledButton(content=ft.Text("Jamaah Tahlil (Lihat Rekapan)", color="white"), style=ft.ButtonStyle(bgcolor="#198754", shape=ft.RoundedRectangleBorder(radius=8)), width=350, height=50, on_click=buka_halaman_jamaah)

    view_menu_utama = ft.Container(
        alignment=ft.Alignment(0, 0),
        content=ft.Column([
            ft.Icon(ft.Icons.ACCOUNT_BALANCE_WALLET_ROUNDED, color="#0F5132", size=50),
            ft.Text("SISTEM KAS JAMAAH TAHLIL", size=22, weight=ft.FontWeight.BOLD, color="#0F5132"),
            ft.Text("Silakan Pilih Menu Akses Anda:", size=14, italic=True, color="grey"),
            ft.Container(height=15), btn_menu_bendahara, container_pin, ft.Container(height=5), btn_menu_jamaah,
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER), padding=30
    )

    # --- VIEW: HALAMAN BENDAHARA ---
    btn_kembali_b = ft.TextButton(content=ft.Text("MENU UTAMA", color="#0F5132", weight=ft.FontWeight.BOLD), icon=ft.Icons.ARROW_BACK, icon_color="#0F5132", on_click=buka_menu_utama)
    btn_simpan_kas = ft.FilledButton(content=ft.Text("Simpan Pembayaran Kas", color="white"), style=ft.ButtonStyle(bgcolor="#0F5132", shape=ft.RoundedRectangleBorder(radius=8)), width=350, height=45, on_click=simpan_klik)
    btn_simpan_arisan = ft.FilledButton(content=ft.Text("Simpan Data Arisan", color="white"), style=ft.ButtonStyle(bgcolor="#198754", shape=ft.RoundedRectangleBorder(radius=8)), width=350, height=45, on_click=simpan_arisan_klik)
    
    # BARU: Button Simpan Amal
    btn_simpan_amal = ft.FilledButton(content=ft.Text("Simpan Uang Amal", color="white"), style=ft.ButtonStyle(bgcolor="#7A1CAC", shape=ft.RoundedRectangleBorder(radius=8)), width=350, height=45, on_click=simpan_amal_klik)

    view_halaman_bendahara = ft.Container(
        content=ft.Column([
            btn_kembali_b,
            ft.Container(content=ft.Text(string_tanggal, size=12, weight=ft.FontWeight.BOLD, color="#0F5132"), bgcolor="#E8F5E9", padding=10, border_radius=20),
            ft.Text("HALAMAN INPUT BENDAHARA", size=18, weight=ft.FontWeight.BOLD, color="#0F5132"),
            ft.Divider(color="#0F5132"),
            
            row_info_bendahara,
            ft.Container(height=10),
            
            ft.Text("1. Input Pembayaran Kas", size=14, weight=ft.FontWeight.BOLD, color="#0F5132"),
            dropdown_nama, dropdown_iuran, ft.Container(height=5), btn_simpan_kas, text_status,
            ft.Divider(color="#E0E0E0"),
            
            # SEKSI BARU: UI Input Amal Jariyah
            ft.Text("2. Input Amal Jariyah (Tanpa Nama)", size=14, weight=ft.FontWeight.BOLD, color="#7A1CAC"),
            dropdown_nominal_amal, ft.Container(height=5), btn_simpan_amal, text_status_amal,
            ft.Divider(color="#E0E0E0"),
            
            ft.Text("3. Input Penerima Arisan Baru", size=14, weight=ft.FontWeight.BOLD, color="#198754"),
            dropdown_nama_arisan, ft.Container(height=2), info_tanggal_kunci, ft.Container(height=5), btn_simpan_arisan, text_status_arisan,
            
            ft.Container(height=15),
            ft.Text("Histori Transaksi Kas Masuk", size=14, weight=ft.FontWeight.BOLD, color="#0F5132"),
            tabel_bendahara,
            
            # SEKSI BARU: Log Histori Amal Hari Ini
            ft.Container(height=15),
            ft.Text("Histori Amal Masuk", size=14, weight=ft.FontWeight.BOLD, color="#7A1CAC"),
            tabel_amal_bendahara,
            
            ft.Container(height=15),
            ft.Text("Histori Penerima Arisan", size=14, weight=ft.FontWeight.BOLD, color="#198754"),
            tabel_arisan_bendahara
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER), padding=20
    )

    # --- VIEW: HALAMAN JAMAAH ---
    btn_kembali_j = ft.TextButton(content=ft.Text("MENU UTAMA", color="#0F5132", weight=ft.FontWeight.BOLD), icon=ft.Icons.ARROW_BACK, icon_color="#0F5132", on_click=buka_menu_utama)
    konten_kas = ft.Container(content=ft.Column([ft.Text("Pencarian Riwayat Mandiri:"), ft.Row([dropdown_cari_jamaah, btn_reset_cari], alignment=ft.MainAxisAlignment.CENTER), ft.Container(height=15), tabel_jamaah], horizontal_alignment=ft.CrossAxisAlignment.CENTER), visible=True)
    konten_arisan = ft.Container(content=ft.Column([ft.Text("Daftar Jamaah yang Sudah Dapat Arisan:"), tabel_arisan], horizontal_alignment=ft.CrossAxisAlignment.CENTER), visible=False)

    def tampilkan_sub_info(mode):
        if mode == "kas":
            konten_kas.visible = True; konten_arisan.visible = False
            btn_kas.bgcolor = "#0F5132"; btn_kas_text.color = "white"
            btn_arisan.bgcolor = "#E0E0E0"; btn_arisan_text.color = "black"
        else:
            konten_kas.visible = False; konten_arisan.visible = True
            btn_kas.bgcolor = "#E0E0E0"; btn_kas_text.color = "black"
            btn_arisan.bgcolor = "#0F5132"; btn_arisan_text.color = "white"
        page.update()

    btn_kas_text = ft.Text("Histori Uang Kas", color="white", weight=ft.FontWeight.BOLD, size=15)
    btn_kas = ft.Container(content=btn_kas_text, bgcolor="#0F5132", padding=12, border_radius=5, on_click=lambda e: tampilkan_sub_info("kas"))
    btn_arisan_text = ft.Text("Penerima Arisan", color="black", weight=ft.FontWeight.BOLD, size=15)
    btn_arisan = ft.Container(content=btn_arisan_text, bgcolor="#E0E0E0", padding=12, border_radius=5, on_click=lambda e: tampilkan_sub_info("arisan"))

    view_halaman_jamaah = ft.Container(
    alignment=ft.Alignment(0, -1),
    content=ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            btn_kembali_j,

            ft.Container(
                content=ft.Text(
                    string_tanggal,
                    size=12,
                    weight=ft.FontWeight.BOLD,
                    color="#0F5132"
                ),
                bgcolor="#E8F5E9",
                padding=10,
                border_radius=20
            ),

            ft.Text(
                "REKAPAN KAS JAMAAH TAHLIL GPA RAYA",
                size=18,
                weight=ft.FontWeight.BOLD,
                color="#0F5132",
                text_align=ft.TextAlign.CENTER
            ),

            ft.Divider(),
            row_info_jamaah,
            ft.Container(height=10),

            ft.Row(
                [btn_kas, btn_arisan],
                alignment=ft.MainAxisAlignment.CENTER
            ),

            ft.Container(height=15),

            konten_kas,
            konten_arisan
        ]
    ),
    padding=20,
    width=640
)

    buka_menu_utama()

ft.app(target=main, view=ft.AppView.WEB_BROWSER)
