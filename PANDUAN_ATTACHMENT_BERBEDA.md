# 📎 Panduan Attachment Berbeda untuk Setiap Perusahaan

## 🎯 **Fitur Baru: Attachment Spesifik per Perusahaan**

Aplikasi sekarang mendukung pengiriman file attachment yang berbeda untuk setiap perusahaan. Ini sangat berguna untuk:
- Portfolio yang disesuaikan dengan industri perusahaan
- Proposal yang spesifik untuk kebutuhan klien
- Brochure yang relevan dengan bisnis target

## 📋 **Cara Menggunakan:**

### **1. Siapkan Folder Attachment**
```
📁 Folder Attachment/
├── portfolio_pt_maju_bersama.pdf
├── proposal_cv_sukses_mandiri.pdf
├── brochure_ud_makmur_jaya.pdf
├── portfolio_pt_teknologi_canggih.pdf
└── proposal_startup_digital.pdf
```

### **2. Update File CSV**
Tambahkan kolom `attachment_file` di CSV:

```csv
email,nama_perusahaan,attachment_file
client1@example.com,PT Maju Bersama,portfolio_pt_maju_bersama.pdf
client2@business.com,CV Sukses Mandiri,proposal_cv_sukses_mandiri.pdf
client3@company.com,UD Makmur Jaya,brochure_ud_makmur_jaya.pdf
```

### **3. Konfigurasi di Aplikasi**
1. **Pilih Folder Attachment**: Klik "Pilih Folder" dan pilih folder yang berisi file-file attachment
2. **File CSV**: Pilih file CSV yang sudah diupdate dengan kolom `attachment_file`
3. **Kirim Email**: Aplikasi akan otomatis melampirkan file yang sesuai

## 🔧 **Logika Pengiriman Attachment:**

### **Prioritas 1: Attachment Spesifik**
- Jika folder attachment dipilih DAN ada nama file di CSV
- Aplikasi akan mencari file di folder tersebut
- Jika file ditemukan, akan dilampirkan

### **Prioritas 2: Attachment Tunggal**
- Jika tidak ada attachment spesifik
- Aplikasi akan menggunakan file attachment tunggal (jika dipilih)

### **Prioritas 3: Tanpa Attachment**
- Jika tidak ada attachment yang dipilih
- Email akan dikirim tanpa attachment

## 📝 **Format Nama File:**

### **Rekomendasi Penamaan:**
```
[tipe]_[nama_perusahaan].[ekstensi]

Contoh:
- portfolio_pt_maju_bersama.pdf
- proposal_cv_sukses_mandiri.pdf
- brochure_ud_makmur_jaya.pdf
- presentation_startup_digital.pptx
```

### **Format yang Didukung:**
- **PDF**: `.pdf` - Portfolio, proposal, brochure
- **Word**: `.doc`, `.docx` - Dokumen proposal
- **PowerPoint**: `.ppt`, `.pptx` - Presentasi
- **Image**: `.jpg`, `.jpeg`, `.png`, `.gif` - Screenshot, logo

## 🎨 **Contoh Penggunaan:**

### **Skenario 1: Portfolio Berbeda**
```
CSV:
email,nama_perusahaan,attachment_file
tech@company.com,PT Teknologi,portfolio_tech.pdf
retail@company.com,PT Retail,portfolio_retail.pdf
finance@company.com,PT Finance,portfolio_finance.pdf

Folder:
📁 Attachments/
├── portfolio_tech.pdf (portfolio untuk industri teknologi)
├── portfolio_retail.pdf (portfolio untuk retail)
└── portfolio_finance.pdf (portfolio untuk keuangan)
```

### **Skenario 2: Proposal Spesifik**
```
CSV:
email,nama_perusahaan,attachment_file
client1@company.com,PT Maju,proposal_website_pt_maju.pdf
client2@company.com,CV Sukses,proposal_ecommerce_cv_sukses.pdf

Folder:
📁 Proposals/
├── proposal_website_pt_maju.pdf
└── proposal_ecommerce_cv_sukses.pdf
```

## ⚠️ **Tips dan Catatan:**

### **1. Penamaan File**
- Gunakan nama file yang unik
- Hindari spasi, gunakan underscore (_)
- Pastikan ekstensi file benar

### **2. Struktur Folder**
- Semua file attachment dalam satu folder
- Nama file di CSV harus sama dengan nama file di folder
- Case sensitive (huruf besar/kecil harus sama)

### **3. Validasi**
- Aplikasi akan mengecek keberadaan file
- Jika file tidak ditemukan, akan skip attachment
- Pesan error akan ditampilkan di console

### **4. Fallback**
- Jika attachment spesifik tidak ditemukan
- Aplikasi akan menggunakan attachment tunggal
- Jika tidak ada attachment tunggal, email tanpa attachment

## 🔍 **Troubleshooting:**

### **File tidak dilampirkan:**
1. Periksa nama file di CSV sama dengan nama file di folder
2. Periksa ekstensi file (.pdf, .docx, dll)
3. Periksa case sensitivity (huruf besar/kecil)
4. Periksa path folder yang dipilih

### **Error "File not found":**
1. Pastikan file ada di folder yang dipilih
2. Periksa nama file di CSV
3. Pastikan tidak ada spasi atau karakter khusus

---

**Dibuat oleh PT Niaga Expert Teknologi (NEXT-IT)** 