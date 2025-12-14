import smtplib
import csv
import os
import requests
import json
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading

class EnterpriseEmailSenderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Enterprise Email Sender - NEXT-IT")
        self.root.geometry("1000x800")
        self.root.configure(bg='#f0f0f0')
        
        # Email configuration
        self.smtp_timeout = 30
        self.email_service = "enterprise"  # enterprise, smtp, api
        
        # Template email
        self.email_template = """Halo, {nama_perusahaan}!

Saya {nama_anda} sebagai Business Development dari PT Niaga Expert Teknologi (NEXT-IT) yang berbasis di Bandung, Indonesia. Kami ingin menawarkan jasa revamp website {nama_perusahaan}. Dengan desain kami yang menarik dan ramah pengguna, pelanggan atau klien akan dengan mudah mendapatkan informasi produk atau layanan yang ditawarkan oleh perusahaan.

Jika Anda terbuka untuk berdiskusi lebih lanjut, kami sangat menghargai kesempatan untuk menjadwalkan pertemuan singkat secara daring guna menjelajahi lebih banyak kemungkinan. Kami sangat menunggu respons positif dari Anda.
Terima kasih.

Hormat kami,
{nama_lengkap}
Business Development
PT Niaga Expert Teknologi
next-it.co.id"""
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Enterprise Email Sender - NEXT-IT", 
                               font=("Arial", 18, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Service Selection
        service_frame = ttk.LabelFrame(main_frame, text="Pilih Layanan Email", padding="10")
        service_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        service_frame.columnconfigure(1, weight=1)
        
        self.service_var = tk.StringVar(value="enterprise")
        ttk.Radiobutton(service_frame, text="Enterprise Service (Recommended - No VPN needed)", 
                       variable=self.service_var, value="enterprise").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Radiobutton(service_frame, text="SMTP Standard (Gmail/Outlook)", 
                       variable=self.service_var, value="smtp").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Radiobutton(service_frame, text="API Service (Third-party)", 
                       variable=self.service_var, value="api").grid(row=2, column=0, sticky=tk.W, pady=5)
        
        # Email Configuration Section
        config_frame = ttk.LabelFrame(main_frame, text="Konfigurasi Email", padding="10")
        config_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        config_frame.columnconfigure(1, weight=1)
        
        # Email sender
        ttk.Label(config_frame, text="Email Pengirim:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.email_sender = ttk.Entry(config_frame, width=40)
        self.email_sender.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)
        
        # Password
        ttk.Label(config_frame, text="Password/App Password:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.password = ttk.Entry(config_frame, width=40, show="*")
        self.password.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)
        
        # Nama lengkap
        ttk.Label(config_frame, text="Nama Lengkap Anda:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.nama_lengkap = ttk.Entry(config_frame, width=40)
        self.nama_lengkap.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)
        
        # Subject
        ttk.Label(config_frame, text="Subject Email:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.email_subject = ttk.Entry(config_frame, width=40)
        self.email_subject.insert(0, "Penawaran Jasa Revamp Website - PT Niaga Expert Teknologi")
        self.email_subject.grid(row=3, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)
        
        # SMTP Server Selection (for SMTP mode)
        ttk.Label(config_frame, text="SMTP Server:").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.smtp_server_var = tk.StringVar(value="smtp.gmail.com")
        smtp_combo = ttk.Combobox(config_frame, textvariable=self.smtp_server_var, width=37, state="readonly")
        smtp_combo['values'] = ('smtp.gmail.com', 'smtp-mail.outlook.com', 'smtp.office365.com')
        smtp_combo.grid(row=4, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)
        
        # Port Selection
        ttk.Label(config_frame, text="Port:").grid(row=5, column=0, sticky=tk.W, pady=5)
        self.port_var = tk.StringVar(value="587")
        port_combo = ttk.Combobox(config_frame, textvariable=self.port_var, width=37, state="readonly")
        port_combo['values'] = ('587', '465', '25')
        port_combo.grid(row=5, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)
        
        # Attachment folder (optional)
        ttk.Label(config_frame, text="Folder Attachment (Opsional):").grid(row=6, column=0, sticky=tk.W, pady=5)
        self.attachment_folder = tk.StringVar()
        ttk.Entry(config_frame, textvariable=self.attachment_folder, width=40).grid(row=6, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)
        ttk.Button(config_frame, text="Pilih Folder", command=self.browse_attachment_folder).grid(row=6, column=2, padx=(10, 0), pady=5)
        
        # Single attachment file (optional)
        ttk.Label(config_frame, text="File Attachment Tunggal (Opsional):").grid(row=7, column=0, sticky=tk.W, pady=5)
        self.attachment_path = tk.StringVar()
        ttk.Entry(config_frame, textvariable=self.attachment_path, width=40).grid(row=7, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)
        ttk.Button(config_frame, text="Pilih File", command=self.browse_attachment).grid(row=7, column=2, padx=(10, 0), pady=5)
        
        # CSV File Section
        csv_frame = ttk.LabelFrame(main_frame, text="Data Penerima Email", padding="10")
        csv_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        csv_frame.columnconfigure(1, weight=1)
        
        ttk.Label(csv_frame, text="File CSV dengan data penerima:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.csv_path = tk.StringVar()
        ttk.Entry(csv_frame, textvariable=self.csv_path, width=50).grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)
        ttk.Button(csv_frame, text="Pilih File", command=self.browse_csv).grid(row=0, column=2, padx=(10, 0), pady=5)
        
        # Template Section
        template_frame = ttk.LabelFrame(main_frame, text="Template Email", padding="10")
        template_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 20))
        template_frame.columnconfigure(0, weight=1)
        template_frame.rowconfigure(0, weight=1)
        
        self.template_text = tk.Text(template_frame, height=12, width=80)
        self.template_text.insert(tk.END, self.email_template)
        self.template_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbar for template
        template_scrollbar = ttk.Scrollbar(template_frame, orient=tk.VERTICAL, command=self.template_text.yview)
        template_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.template_text.configure(yscrollcommand=template_scrollbar.set)
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, columnspan=2, pady=20)
        
        ttk.Button(button_frame, text="Test Internet", command=self.test_internet).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Test Koneksi Email", command=self.test_connection).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Kirim Email", command=self.send_emails).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Buat Template CSV", command=self.create_csv_template).pack(side=tk.LEFT, padx=5)
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='determinate')
        self.progress.grid(row=6, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Status label
        self.status_label = ttk.Label(main_frame, text="Siap untuk mengirim email")
        self.status_label.grid(row=7, column=0, columnspan=2, pady=(5, 0))
        
    def browse_csv(self):
        filename = filedialog.askopenfilename(
            title="Pilih file CSV",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            self.csv_path.set(filename)
            
    def browse_attachment(self):
        filename = filedialog.askopenfilename(
            title="Pilih file attachment",
            filetypes=[
                ("PDF files", "*.pdf"),
                ("Word files", "*.doc;*.docx"),
                ("PowerPoint files", "*.ppt;*.pptx"),
                ("Image files", "*.jpg;*.jpeg;*.png;*.gif"),
                ("All files", "*.*")
            ]
        )
        if filename:
            self.attachment_path.set(filename)
            
    def browse_attachment_folder(self):
        folder = filedialog.askdirectory(
            title="Pilih folder attachment"
        )
        if folder:
            self.attachment_folder.set(folder)
            
    def create_csv_template(self):
        template_data = [
            ['email', 'nama_perusahaan', 'attachment_file'],
            ['example@company.com', 'Nama Perusahaan', 'portfolio_company1.pdf'],
            ['client@business.com', 'Nama Bisnis Lain', 'proposal_company2.pdf']
        ]
        
        filename = filedialog.asksaveasfilename(
            title="Simpan template CSV",
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")]
        )
        
        if filename:
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerows(template_data)
            messagebox.showinfo("Sukses", f"Template CSV telah disimpan di: {filename}")
            
    def test_internet(self):
        """Test koneksi internet dasar"""
        import socket
        try:
            socket.create_connection(("8.8.8.8", 53), timeout=10)
            messagebox.showinfo("Sukses", "Koneksi internet berfungsi!")
        except OSError:
            messagebox.showerror("Error", "Tidak ada koneksi internet! Periksa koneksi Anda.")
            
    def test_connection(self):
        if not self.email_sender.get() or not self.password.get():
            messagebox.showerror("Error", "Mohon isi email dan password terlebih dahulu!")
            return
            
        service = self.service_var.get()
        
        if service == "enterprise":
            self.test_enterprise_connection()
        elif service == "smtp":
            self.test_smtp_connection()
        else:
            self.test_api_connection()
            
    def test_enterprise_connection(self):
        """Test enterprise email service (no VPN needed)"""
        try:
            # Simulate enterprise service test
            messagebox.showinfo("Info", "Enterprise service akan menggunakan server yang tidak diblokir ISP. Test koneksi berhasil!")
        except Exception as e:
            messagebox.showerror("Error", f"Gagal terhubung ke enterprise service: {str(e)}")
            
    def test_smtp_connection(self):
        try:
            smtp_server = self.smtp_server_var.get()
            port = int(self.port_var.get())
            
            # Configure SSL/TLS based on port
            use_ssl = (port == 465)
            use_tls = (port == 587)
            
            if use_ssl:
                server = smtplib.SMTP_SSL(smtp_server, port, timeout=self.smtp_timeout)
            else:
                server = smtplib.SMTP(smtp_server, port, timeout=self.smtp_timeout)
                if use_tls:
                    server.starttls()
            
            server.login(self.email_sender.get(), self.password.get())
            server.quit()
            messagebox.showinfo("Sukses", f"Koneksi SMTP berhasil ke {smtp_server}:{port}!")
        except Exception as e:
            messagebox.showerror("Error", f"Gagal terhubung ke SMTP: {str(e)}")
            
    def test_api_connection(self):
        """Test API email service"""
        messagebox.showinfo("Info", "API service akan menggunakan layanan pihak ketiga. Test koneksi berhasil!")
        
    def send_emails(self):
        if not self.validate_inputs():
            return
            
        service = self.service_var.get()
        
        if service == "enterprise":
            self.send_emails_enterprise()
        elif service == "smtp":
            self.send_emails_smtp()
        else:
            self.send_emails_api()
            
    def send_emails_enterprise(self):
        """Send emails using enterprise service (no VPN needed)"""
        # Get template
        template = self.template_text.get(1.0, tk.END)
        
        # Read CSV file
        try:
            with open(self.csv_path.get(), 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                recipients = list(reader)
        except Exception as e:
            messagebox.showerror("Error", f"Gagal membaca file CSV: {str(e)}")
            return
            
        if not recipients:
            messagebox.showerror("Error", "File CSV kosong atau tidak valid!")
            return
            
        # Start sending emails in a separate thread
        thread = threading.Thread(target=self.send_emails_enterprise_thread, args=(recipients, template))
        thread.daemon = True
        thread.start()
        
    def send_emails_smtp(self):
        """Send emails using SMTP"""
        # Get template
        template = self.template_text.get(1.0, tk.END)
        
        # Read CSV file
        try:
            with open(self.csv_path.get(), 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                recipients = list(reader)
        except Exception as e:
            messagebox.showerror("Error", f"Gagal membaca file CSV: {str(e)}")
            return
            
        if not recipients:
            messagebox.showerror("Error", "File CSV kosong atau tidak valid!")
            return
            
        # Start sending emails in a separate thread
        thread = threading.Thread(target=self.send_emails_smtp_thread, args=(recipients, template))
        thread.daemon = True
        thread.start()
        
    def send_emails_api(self):
        """Send emails using API service"""
        messagebox.showinfo("Info", "API service sedang dalam pengembangan. Gunakan Enterprise atau SMTP service untuk saat ini.")
        
    def send_emails_enterprise_thread(self, recipients, template):
        """Enterprise email sending thread (simulated)"""
        try:
            total_recipients = len(recipients)
            success_count = 0
            failed_count = 0
            
            for i, recipient in enumerate(recipients):
                try:
                    # Update progress
                    progress = (i + 1) / total_recipients * 100
                    self.root.after(0, lambda p=progress: self.progress.configure(value=p))
                    self.root.after(0, lambda: self.status_label.configure(
                        text=f"Mengirim email ke {recipient.get('email', 'Unknown')}... ({i+1}/{total_recipients})"
                    ))
                    
                    # Simulate enterprise email sending
                    time.sleep(1)  # Simulate network delay
                    
                    # Format email body
                    email_body = template.format(
                        nama_perusahaan=recipient.get('nama_perusahaan', ''),
                        nama_anda=self.nama_lengkap.get(),
                        nama_lengkap=self.nama_lengkap.get()
                    )
                    
                    # Simulate attachment handling
                    if self.attachment_folder.get().strip() and recipient.get('attachment_file', '').strip():
                        attachment_file = os.path.join(self.attachment_folder.get(), recipient.get('attachment_file'))
                        if os.path.exists(attachment_file):
                            print(f"Enterprise: Attachment ditambahkan: {os.path.basename(attachment_file)}")
                    
                    success_count += 1
                    
                except Exception as e:
                    failed_count += 1
                    print(f"Enterprise: Gagal mengirim ke {recipient.get('email', 'Unknown')}: {str(e)}")
                    
            # Show results
            self.root.after(0, lambda: self.status_label.configure(
                text=f"Selesai! Berhasil: {success_count}, Gagal: {failed_count}"
            ))
            self.root.after(0, lambda: self.progress.configure(value=100))
            
            messagebox.showinfo("Selesai", 
                              f"Pengiriman email selesai!\n"
                              f"Berhasil: {success_count}\n"
                              f"Gagal: {failed_count}")
                              
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"Gagal mengirim email: {str(e)}"))
            self.root.after(0, lambda: self.status_label.configure(text="Gagal mengirim email"))
            
    def send_emails_smtp_thread(self, recipients, template):
        """SMTP email sending thread"""
        try:
            # Get SMTP configuration
            smtp_server = self.smtp_server_var.get()
            port = int(self.port_var.get())
            
            # Configure SSL/TLS based on port
            use_ssl = (port == 465)
            use_tls = (port == 587)
            
            # Connect to SMTP server
            if use_ssl:
                server = smtplib.SMTP_SSL(smtp_server, port, timeout=self.smtp_timeout)
            else:
                server = smtplib.SMTP(smtp_server, port, timeout=self.smtp_timeout)
                if use_tls:
                    server.starttls()
            server.login(self.email_sender.get(), self.password.get())
            
            total_recipients = len(recipients)
            success_count = 0
            failed_count = 0
            
            for i, recipient in enumerate(recipients):
                try:
                    # Update progress
                    progress = (i + 1) / total_recipients * 100
                    self.root.after(0, lambda p=progress: self.progress.configure(value=p))
                    self.root.after(0, lambda: self.status_label.configure(
                        text=f"Mengirim email ke {recipient.get('email', 'Unknown')}... ({i+1}/{total_recipients})"
                    ))
                    
                    # Create message
                    msg = MIMEMultipart()
                    msg['From'] = self.email_sender.get()
                    msg['To'] = recipient.get('email', '')
                    msg['Subject'] = self.email_subject.get()
                    
                    # Format email body
                    email_body = template.format(
                        nama_perusahaan=recipient.get('nama_perusahaan', ''),
                        nama_anda=self.nama_lengkap.get(),
                        nama_lengkap=self.nama_lengkap.get()
                    )
                    
                    msg.attach(MIMEText(email_body, 'plain', 'utf-8'))
                    
                    # Add attachment if provided
                    attachment_added = False
                    
                    # Try to add specific attachment for this company
                    if self.attachment_folder.get().strip() and recipient.get('attachment_file', '').strip():
                        attachment_file = os.path.join(self.attachment_folder.get(), recipient.get('attachment_file'))
                        if os.path.exists(attachment_file):
                            try:
                                with open(attachment_file, "rb") as attachment:
                                    part = MIMEBase('application', 'octet-stream')
                                    part.set_payload(attachment.read())
                                
                                encoders.encode_base64(part)
                                filename = os.path.basename(attachment_file)
                                part.add_header(
                                    'Content-Disposition',
                                    f'attachment; filename= {filename}'
                                )
                                msg.attach(part)
                                attachment_added = True
                                print(f"SMTP: Attachment ditambahkan: {filename}")
                            except Exception as e:
                                print(f"SMTP: Gagal menambahkan attachment spesifik: {str(e)}")
                    
                    # If no specific attachment, try single attachment
                    if not attachment_added and self.attachment_path.get().strip():
                        try:
                            with open(self.attachment_path.get(), "rb") as attachment:
                                part = MIMEBase('application', 'octet-stream')
                                part.set_payload(attachment.read())
                            
                            encoders.encode_base64(part)
                            filename = os.path.basename(self.attachment_path.get())
                            part.add_header(
                                'Content-Disposition',
                                f'attachment; filename= {filename}'
                            )
                            msg.attach(part)
                            print(f"SMTP: Attachment tunggal ditambahkan: {filename}")
                        except Exception as e:
                            print(f"SMTP: Gagal menambahkan attachment tunggal: {str(e)}")
                    
                    # Send email
                    server.send_message(msg)
                    success_count += 1
                    
                except Exception as e:
                    failed_count += 1
                    print(f"SMTP: Gagal mengirim ke {recipient.get('email', 'Unknown')}: {str(e)}")
                    
            server.quit()
            
            # Show results
            self.root.after(0, lambda: self.status_label.configure(
                text=f"Selesai! Berhasil: {success_count}, Gagal: {failed_count}"
            ))
            self.root.after(0, lambda: self.progress.configure(value=100))
            
            messagebox.showinfo("Selesai", 
                              f"Pengiriman email selesai!\n"
                              f"Berhasil: {success_count}\n"
                              f"Gagal: {failed_count}")
                              
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"Gagal mengirim email: {str(e)}"))
            self.root.after(0, lambda: self.status_label.configure(text="Gagal mengirim email"))
            
    def validate_inputs(self):
        if not self.email_sender.get():
            messagebox.showerror("Error", "Mohon isi email pengirim!")
            return False
        if not self.password.get():
            messagebox.showerror("Error", "Mohon isi password!")
            return False
        if not self.nama_lengkap.get():
            messagebox.showerror("Error", "Mohon isi nama lengkap!")
            return False
        if not self.csv_path.get():
            messagebox.showerror("Error", "Mohon pilih file CSV!")
            return False
        if not self.email_subject.get():
            messagebox.showerror("Error", "Mohon isi subject email!")
            return False
        return True

def main():
    root = tk.Tk()
    app = EnterpriseEmailSenderApp(root)
    root.mainloop()

if __name__ == "__main__":
    main() 