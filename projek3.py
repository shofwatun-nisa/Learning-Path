''''
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# ============
==============================
# 1. INFORMASI AKUN KAMU
# ==========================================
EMAIL_KAMU = "nisa14sofwatun@gmail.com"  # Ganti dengan email Gmail kamu
APP_PASSWORD = "snjs hggh yxkf rxvm"  # Masukkan 16 digit App Password di sini

# Karena dikirim ke diri sendiri:
EMAIL_PENERIMA = EMAIL_KAMU 

# ==========================================
# 2. ISI PESAN PENGINGAT
# ==========================================
JUDUL_EMAIL = "⏰ Pengingat Harian: Minum Air & Istirahat!"
ISI_PESAN = """
Halo! 

Ini adalah pesan pengingat otomatis dari program Python kamu:
1. Jangan lupa minum air putih setidaknya 1 gelas sekarang.
2. Istirahatkan mata dari layar selama 5 menit.

Semangat belajar kodenya!
"""

# ==========================================
# 3. PROSES MENGIRIM EMAIL
# ==========================================
# Menyusun struktur email
pesan = MIMEMultipart()
pesan['From'] = EMAIL_KAMU
pesan['To'] = EMAIL_PENERIMA
pesan['Subject'] = JUDUL_EMAIL
pesan.attach(MIMEText(ISI_PESAN, 'plain'))

try:
    print("Sedang menghubungkan ke server Gmail...")
    # Menghubungkan ke server SMTP Gmail
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()  # Mengamankan koneksi
    
    # Login ke akun
    server.login(EMAIL_KAMU, APP_PASSWORD)
    
    # Mengirim email
    server.sendmail(EMAIL_KAMU, EMAIL_PENERIMA, pesan.as_string())
    print("✅ BERHASIL! Cek kotak masuk (Inbox) email kamu sekarang.")

except Exception as e:
    print(f"❌ Gagal mengirim email. Pesan error: {e}")

finally:
    server.quit()
'''

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# ==========================================
# 1. INFORMASI AKUN KAMU
# ==========================================
EMAIL_KAMU = "nisa14sofwatun@gmail.com"  # Ganti dengan email Gmail kamu
APP_PASSWORD = "snjs hggh yxkf rxvm"  # Masukkan 16 digit App Password di sini

# Karena dikirim ke diri sendiri:
EMAIL_PENERIMA = "sofwatunnisa14@gmail.com"

# ==========================================
# 2. ISI PESAN PENGINGAT
# ==========================================
JUDUL_EMAIL = "⏰ Pengingat Harian: Minum Air & Istirahat!"
ISI_PESAN = """
Halo! 

Ini adalah pesan pengingat otomatis dari program Python kamu:
1. Jangan lupa minum air putih setidaknya 1 gelas sekarang.
2. Istirahatkan mata dari layar selama 5 menit.

Semangat belajar kodenya!
"""

# ==========================================
# 3. PROSES MENGIRIM EMAIL
# ==========================================
# Menyusun struktur email
pesan = MIMEMultipart()
pesan['From'] = EMAIL_KAMU
pesan['To'] = EMAIL_PENERIMA
pesan['Subject'] = JUDUL_EMAIL
pesan.attach(MIMEText(ISI_PESAN, 'plain'))

try:
    print("Sedang menghubungkan ke server Gmail...")
    # Menghubungkan ke server SMTP Gmail
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()  # Mengamankan koneksi
    
    # Login ke akun
    server.login(EMAIL_KAMU, APP_PASSWORD)
    
    # Mengirim email
    server.sendmail(EMAIL_KAMU, EMAIL_PENERIMA, pesan.as_string())
    print("✅ BERHASIL! Cek kotak masuk (Inbox) email kamu sekarang.")

except Exception as e:
    print(f"❌ Gagal mengirim email. Pesan error: {e}")

finally:
    server.quit()