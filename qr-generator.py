# Program Generate QR Code untuk Link
# Pastikan install library terlebih dahulu: pip install qrcode[pil]

import qrcode
from qrcode.constants import ERROR_CORRECT_H
import os

def generate_qr_code(link, filename=None, box_size=10, border=4, fill_color="black", back_color="white"):
    """
    Fungsi untuk menghasilkan QR Code dari sebuah link
    
    Parameters:
    - link: URL/link yang akan diubah menjadi QR Code
    - filename: Nama file output (default: qr_code.png)
    - box_size: Ukuran box QR Code (default: 10)
    - border: Ketebalan border (default: 4)
    - fill_color: Warna QR Code (default: black)
    - back_color: Warna background (default: white)
    """
    
    try:
        # Jika filename tidak diberikan, buat nama default
        if filename is None:
            filename = f"qr_code_{link.split('//')[-1].split('/')[0].replace('.', '_')}.png"
        
        # Konfigurasi QR Code
        qr = qrcode.QRCode(
            version=1,  # Versi QR Code (1-40)
            error_correction=ERROR_CORRECT_H,  # Error correction level (L, M, Q, H)
            box_size=box_size,
            border=border,
        )
        
        # Tambahkan data link ke QR Code
        qr.add_data(link)
        qr.make(fit=True)
        
        # Buat gambar QR Code
        img = qr.make_image(fill_color=fill_color, back_color=back_color)
        
        # Simpan gambar
        img.save(filename)
        
        print(f"✓ QR Code berhasil dibuat!")
        print(f"  Link: {link}")
        print(f"  File: {filename}")
        print(f"  Ukuran file: {os.path.getsize(filename)} bytes")
        
        return filename
        
    except Exception as e:
        print(f"✗ Error: {e}")
        return None

def main():
    """Fungsi utama untuk interaksi dengan pengguna"""
    
    print("=" * 50)
    print("      GENERATOR QR CODE UNTUK LINK")
    print("=" * 50)
    
    # Pilihan input
    print("\nPilih metode input:")
    print("1. Masukkan link secara manual")
    print("2. Gunakan link contoh (https://www.example.com)")
    
    choice = input("\nPilihan (1/2): ").strip()
    
    if choice == "1":
        link = input("\nMasukkan link/URL: ").strip()
        # Validasi link
        if not (link.startswith("http://") or link.startswith("https://")):
            print("⚠  Link sebaiknya diawali dengan http:// atau https://")
            confirm = input("Lanjutkan? (y/n): ").lower()
            if confirm != 'y':
                return
    elif choice == "2":
        link = "https://www.example.com"
        print(f"\nMenggunakan link contoh: {link}")
    else:
        print("Pilihan tidak valid!")
        return
    
    # Opsi kustomisasi
    print("\n" + "-" * 50)
    print("Kustomisasi QR Code (tekan Enter untuk default):")
    
    filename = input("Nama file output (default: otomatis): ").strip() or None
    
    # Input dengan validasi
    try:
        box_size = input("Ukuran box (default: 10): ").strip()
        box_size = int(box_size) if box_size else 10
        
        border = input("Ketebalan border (default: 4): ").strip()
        border = int(border) if border else 4
        
        fill_color = input("Warna QR Code (default: black): ").strip() or "black"
        back_color = input("Warna background (default: white): ").strip() or "white"
        
    except ValueError:
        print("Input angka tidak valid, menggunakan nilai default.")
        box_size, border = 10, 4
    
    # Generate QR Code
    print("\n" + "=" * 50)
    print("Membuat QR Code...")
    result = generate_qr_code(link, filename, box_size, border, fill_color, back_color)
    
    if result:
        print("\n" + "=" * 50)
        print("Cara penggunaan:")
        print(f"1. File QR Code tersimpan sebagai '{result}'")
        print("2. Scan QR Code menggunakan smartphone atau QR scanner")
        print("3. QR Code akan mengarahkan ke link:", link)
        
        # Tampilkan QR Code di terminal jika di Linux/Mac
        if os.name != 'nt':  # Bukan Windows
            show_in_terminal = input("\nTampilkan QR Code di terminal? (y/n): ").lower()
            if show_in_terminal == 'y':
                try:
                    os.system(f"qrencode -t ASCII '{link}'")
                except:
                    print("Install qrencode untuk menampilkan di terminal")
    
    print("\nTerima kasih telah menggunakan QR Code Generator!")

# Versi minimal (jika hanya butuh fungsi dasar)
def generate_simple_qr(link, filename="qrcode.png"):
    """Versi sederhana untuk generate QR Code"""
    import qrcode
    qr = qrcode.make(link)
    qr.save(filename)
    print(f"QR Code disimpan sebagai {filename}")
    return filename

if __name__ == "__main__":
    # Jalankan program utama
    main()
    
    # Contoh penggunaan cepat:
    # generate_simple_qr("https://www.google.com", "google_qr.png")