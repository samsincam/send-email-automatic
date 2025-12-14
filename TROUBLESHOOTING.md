# Troubleshooting Guide - Aplikasi Kirim Email Otomatis

## 🔧 Masalah Koneksi Email

### Error: "Gagal terhubung ke email: [WinError 10060]"

**Penyebab:**
- Koneksi internet lambat atau tidak stabil
- Firewall memblokir koneksi SMTP
- Server SMTP tidak merespons
- Proxy atau VPN mengganggu koneksi

**Solusi:**

#### 1. Periksa Koneksi Internet
```bash
# Test koneksi ke Google
ping google.com

# Test koneksi ke Gmail SMTP
ping smtp.gmail.com
```

#### 2. Coba Server SMTP Lain
Aplikasi sekarang mendukung multiple SMTP server:
- **Gmail**: `smtp.gmail.com` (port 587)
- **Outlook**: `smtp-mail.outlook.com` (port 587)
- **Office 365**: `smtp.office365.com` (port 587)

#### 3. Periksa Firewall
- Pastikan aplikasi tidak diblokir oleh Windows Firewall
- Tambahkan exception untuk aplikasi Python
- Nonaktifkan sementara antivirus jika perlu

#### 4. Gunakan Koneksi Stabil
- Hindari WiFi publik yang tidak stabil
- Coba koneksi kabel jika memungkinkan
- Restart router jika perlu

### Error: "Autentikasi gagal"

**Penyebab:**
- Password salah
- Menggunakan password Gmail biasa (bukan App Password)
- 2-Factor Authentication belum aktif

**Solusi:**

#### 1. Buat App Password untuk Gmail
1. Buka [Google Account Settings](https://myaccount.google.com/)
2. Pilih "Security" → "2-Step Verification"
3. Scroll ke bawah → "App passwords"
4. Generate password baru untuk aplikasi
5. Gunakan password ini di aplikasi

#### 2. Pastikan 2-Factor Authentication Aktif
- Tidak bisa menggunakan App Password tanpa 2FA
- Aktifkan 2FA terlebih dahulu

### Error: "SMTP server connection failed"

**Solusi:**
1. **Coba server lain** dari dropdown SMTP Server
2. **Periksa port**: Pastikan menggunakan port 587
3. **Restart aplikasi** setelah mengubah server
4. **Test koneksi** sebelum mengirim email

## 🚀 Tips Optimasi

### 1. Gunakan Koneksi Stabil
- Koneksi kabel lebih stabil dari WiFi
- Hindari hotspot publik

### 2. Batasi Jumlah Email
- Kirim maksimal 50-100 email per sesi
- Beri jeda 1-2 detik antar email

### 3. Periksa File CSV
- Pastikan format CSV benar
- Periksa alamat email valid
- Hindari karakter khusus di nama perusahaan

### 4. Monitor Progress
- Gunakan progress bar untuk monitoring
- Periksa status label untuk info real-time

## 📞 Dukungan

Jika masalah masih berlanjut:
1. Coba restart aplikasi
2. Restart komputer
3. Periksa koneksi internet
4. Hubungi tim support NEXT-IT

---

**Dibuat oleh PT Niaga Expert Teknologi (NEXT-IT)** 