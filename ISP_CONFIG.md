# Konfigurasi ISP untuk Email Sender

## 🔧 Masalah Koneksi Email dengan ISP

Beberapa ISP (Internet Service Provider) di Indonesia mungkin memblokir port tertentu untuk SMTP. Berikut adalah solusi berdasarkan ISP:

### 📡 ISP yang Sering Bermasalah:

#### 1. **Indihome/Telkom**
- **Masalah**: Sering memblokir port 587 dan 465
- **Solusi**: 
  - Coba port 25 (jika tidak diblokir)
  - Gunakan VPN untuk bypass
  - Hubungi customer service untuk unblock

#### 2. **FirstMedia/Biznet**
- **Masalah**: Kadang memblokir SMTP Gmail
- **Solusi**:
  - Coba port 465 dengan SSL
  - Gunakan Outlook/Office365 sebagai alternatif

#### 3. **CBN/MyRepublic**
- **Masalah**: Firewall ketat
- **Solusi**:
  - Coba semua port (587, 465, 25)
  - Gunakan koneksi mobile hotspot

### 🛠️ Solusi Berdasarkan Port:

#### **Port 587 (TLS)**
```
Server: smtp.gmail.com
Port: 587
Security: STARTTLS
```
- **Cocok untuk**: Kebanyakan koneksi
- **Masalah**: Sering diblokir ISP

#### **Port 465 (SSL)**
```
Server: smtp.gmail.com
Port: 465
Security: SSL
```
- **Cocok untuk**: Koneksi yang memblokir port 587
- **Keuntungan**: Lebih aman, jarang diblokir

#### **Port 25 (Plain)**
```
Server: smtp.gmail.com
Port: 25
Security: None (tidak aman)
```
- **Cocok untuk**: ISP yang memblokir port lain
- **Catatan**: Tidak aman, gunakan hanya jika terpaksa

### 🔄 Langkah Troubleshooting:

#### **Langkah 1: Test Internet**
1. Klik "Test Internet" di aplikasi
2. Pastikan koneksi internet berfungsi

#### **Langkah 2: Coba Port Berbeda**
1. **Port 587** (default) - Coba dulu
2. **Port 465** - Jika 587 gagal
3. **Port 25** - Jika keduanya gagal

#### **Langkah 3: Coba Server Lain**
1. **Gmail** - Coba dulu
2. **Outlook** - Jika Gmail gagal
3. **Office 365** - Alternatif terakhir

#### **Langkah 4: Test Koneksi**
1. Klik "Test Koneksi Email" setelah mengubah setting
2. Periksa pesan error untuk informasi detail

### 📱 Solusi Alternatif:

#### **1. Gunakan Mobile Hotspot**
- Aktifkan hotspot dari HP
- Coba koneksi email melalui hotspot
- ISP mobile biasanya tidak memblokir SMTP

#### **2. Gunakan VPN**
- Install VPN (gratis atau berbayar)
- Coba koneksi email melalui VPN
- Bypass pembatasan ISP

#### **3. Hubungi ISP**
- Telepon customer service ISP
- Minta unblock port 587 dan 465
- Jelaskan untuk keperluan bisnis

### 🎯 Konfigurasi Optimal:

#### **Untuk Indihome:**
```
SMTP Server: smtp.gmail.com
Port: 465
Security: SSL
```

#### **Untuk FirstMedia:**
```
SMTP Server: smtp-mail.outlook.com
Port: 587
Security: STARTTLS
```

#### **Untuk CBN:**
```
SMTP Server: smtp.office365.com
Port: 587
Security: STARTTLS
```

### ⚠️ Catatan Penting:

1. **Port 25** tidak aman, gunakan hanya jika terpaksa
2. **VPN** dapat memperlambat koneksi
3. **Mobile hotspot** mungkin lebih lambat tapi lebih stabil
4. **Hubungi ISP** jika masalah berlanjut

---

**Dibuat oleh PT Niaga Expert Teknologi (NEXT-IT)** 