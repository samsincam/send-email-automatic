import smtplib
import socket
import ssl
import time
from datetime import datetime

def test_basic_connectivity():
    """Test basic internet connectivity"""
    print("=== TEST KONEKSI INTERNET ===")
    
    # Test DNS resolution
    try:
        socket.gethostbyname("google.com")
        print("✅ DNS Resolution: OK")
    except socket.gaierror:
        print("❌ DNS Resolution: FAILED")
        return False
    
    # Test connection to Google DNS
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=10)
        print("✅ Basic Internet: OK")
    except OSError:
        print("❌ Basic Internet: FAILED")
        return False
    
    return True

def test_smtp_servers():
    """Test different SMTP servers and ports"""
    print("\n=== TEST SMTP SERVERS ===")
    
    servers = [
        ("smtp.gmail.com", 587, "STARTTLS"),
        ("smtp.gmail.com", 465, "SSL"),
        ("smtp.gmail.com", 25, "PLAIN"),
        ("smtp-mail.outlook.com", 587, "STARTTLS"),
        ("smtp.office365.com", 587, "STARTTLS"),
    ]
    
    working_servers = []
    
    for server, port, security in servers:
        print(f"\nTesting {server}:{port} ({security})...")
        
        try:
            if port == 465:
                # SSL connection
                sock = socket.create_connection((server, port), timeout=10)
                context = ssl.create_default_context()
                sock = context.wrap_socket(sock, server_hostname=server)
                print(f"✅ {server}:{port} - Connection successful")
                working_servers.append((server, port, security))
                sock.close()
            else:
                # Regular connection
                sock = socket.create_connection((server, port), timeout=10)
                print(f"✅ {server}:{port} - Connection successful")
                working_servers.append((server, port, security))
                sock.close()
                
        except Exception as e:
            print(f"❌ {server}:{port} - Failed: {str(e)}")
    
    return working_servers

def test_smtp_authentication(email, password, working_servers):
    """Test SMTP authentication with working servers"""
    print(f"\n=== TEST SMTP AUTHENTICATION ===")
    print(f"Email: {email}")
    
    for server, port, security in working_servers:
        print(f"\nTesting authentication on {server}:{port}...")
        
        try:
            if port == 465:
                # SSL connection
                smtp = smtplib.SMTP_SSL(server, port, timeout=30)
            else:
                # Regular connection with TLS
                smtp = smtplib.SMTP(server, port, timeout=30)
                if port == 587:
                    smtp.starttls()
            
            smtp.login(email, password)
            print(f"✅ Authentication successful on {server}:{port}")
            smtp.quit()
            return (server, port, security)
            
        except smtplib.SMTPAuthenticationError as e:
            print(f"❌ Authentication failed on {server}:{port}: {str(e)}")
        except Exception as e:
            print(f"❌ Connection failed on {server}:{port}: {str(e)}")
    
    return None

def main():
    print("🔍 DIAGNOSIS KONEKSI EMAIL")
    print("=" * 50)
    print(f"Waktu: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Test basic connectivity
    if not test_basic_connectivity():
        print("\n❌ MASALAH: Tidak ada koneksi internet!")
        print("Solusi: Periksa koneksi internet Anda")
        return
    
    # Test SMTP servers
    working_servers = test_smtp_servers()
    
    if not working_servers:
        print("\n❌ MASALAH: Semua server SMTP tidak dapat diakses!")
        print("Solusi: Coba gunakan VPN atau hubungi ISP")
        return
    
    print(f"\n✅ {len(working_servers)} server dapat diakses")
    
    # Test authentication
    email = input("\nMasukkan email Anda: ")
    password = input("Masukkan password/app password: ")
    
    if not email or not password:
        print("❌ Email atau password kosong!")
        return
    
    working_config = test_smtp_authentication(email, password, working_servers)
    
    if working_config:
        server, port, security = working_config
        print(f"\n🎉 KONFIGURASI YANG BEKERJA:")
        print(f"Server: {server}")
        print(f"Port: {port}")
        print(f"Security: {security}")
        print(f"\nGunakan konfigurasi ini di aplikasi email sender!")
    else:
        print("\n❌ MASALAH: Autentikasi gagal di semua server!")
        print("Solusi:")
        print("1. Pastikan email dan password benar")
        print("2. Gunakan App Password untuk Gmail")
        print("3. Aktifkan 2-Factor Authentication")

if __name__ == "__main__":
    main() 