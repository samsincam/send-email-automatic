# Aplikasi Kirim Email Otomatis - NEXT-IT

Aplikasi desktop untuk mengirim email penawaran secara otomatis dengan template yang dapat disesuaikan.

## Fitur Utama

- ✅ Interface GUI yang user-friendly
- ✅ Template email yang dapat disesuaikan
- ✅ Import data penerima dari file CSV
- ✅ **File attachment opsional** (PDF, Word, PowerPoint, Image)
- ✅ Pengiriman email secara otomatis
- ✅ Progress bar untuk monitoring
- ✅ Test koneksi email
- ✅ Validasi input yang komprehensif

## Cara Penggunaan

### 1. Persiapan Email

Aplikasi mendukung multiple email provider:

#### Gmail:
1. **Aktifkan 2-Factor Authentication** di akun Google Anda
2. **Buat App Password**:
   - Buka [Google Account Settings](https://myaccount.google.com/)
   - Pilih "Security" → "2-Step Verification"
   - Scroll ke bawah dan pilih "App passwords"
   - Generate password baru untuk aplikasi ini
   - Gunakan password ini di aplikasi (bukan password Gmail biasa)

#### Outlook/Office365:
1. **Aktifkan 2-Factor Authentication** di akun Microsoft Anda
2. **Buat App Password**:
   - Buka [Microsoft Account Security](https://account.microsoft.com/security)
   - Pilih "Advanced security options"
   - Buat app password untuk aplikasi ini

### 2. Menjalankan Aplikasi

```bash
python email_sender.py
```

### 3. Konfigurasi Aplikasi

1. **Isi Konfigurasi Email**:
   - Email Pengirim: Email Gmail/Outlook/Office365 Anda
   - Password/App Password: App password yang sudah dibuat
   - SMTP Server: Pilih server email (Gmail/Outlook/Office365)
   - Nama Lengkap Anda: Nama lengkap Anda
   - Subject Email: Subject email (sudah terisi default)
   - File Attachment (Opsional): Pilih file untuk dilampirkan (portfolio UI/UX, dll)

2. **Siapkan Data Penerima**:
   - Klik "Buat Template CSV" untuk membuat template
   - Isi data penerima dengan format:
     ```
     email,nama_perusahaan
     client@company.com,Nama Perusahaan
     ```

3. **Pilih File CSV**:
   - Klik "Pilih File" dan pilih file CSV yang sudah dibuat

### 4. Test dan Kirim Email

1. **Test Koneksi**: Klik "Test Koneksi Email" untuk memastikan konfigurasi benar
2. **Kirim Email**: Klik "Kirim Email" untuk mulai mengirim email secara otomatis

## Format Template Email

Template default menggunakan variabel berikut:
- `{nama_perusahaan}`: Nama perusahaan dari CSV
- `{nama_anda}`: Nama lengkap Anda
- `{nama_lengkap}`: Nama lengkap Anda

## File Attachment

Aplikasi mendukung attachment file dengan format:
- **PDF** (.pdf) - Cocok untuk portfolio atau proposal
- **Word** (.doc, .docx) - Dokumen proposal atau penawaran
- **PowerPoint** (.ppt, .pptx) - Presentasi portfolio
- **Image** (.jpg, .jpeg, .png, .gif) - Screenshot UI/UX atau logo

**Note**: Attachment bersifat opsional. Jika tidak diisi, email akan dikirim tanpa attachment.

## Format File CSV

File CSV harus memiliki header dengan kolom:
- `email`: Alamat email penerima
- `nama_perusahaan`: Nama perusahaan penerima

Contoh:
```csv
email,nama_perusahaan
client1@company.com,PT Maju Bersama
client2@business.com,CV Sukses Mandiri
```

## Troubleshooting

### Error "Authentication failed"
- Pastikan menggunakan App Password, bukan password Gmail biasa
- Pastikan 2-Factor Authentication sudah aktif

### Error "SMTP server connection failed"
- Periksa koneksi internet
- Pastikan tidak ada firewall yang memblokir

### Email tidak terkirim
- Periksa alamat email penerima di CSV
- Pastikan format CSV benar
- Cek log error di console

## Keamanan

- Password email tidak disimpan secara permanen
- Gunakan App Password untuk keamanan maksimal
- Jangan share file CSV yang berisi data sensitif

## Dukungan

Untuk bantuan lebih lanjut, silakan hubungi tim development NEXT-IT.

---

**Dibuat oleh PT Niaga Expert Teknologi (NEXT-IT)** 