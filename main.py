import os
import time

# ==============================================================================
# KONFIGURASI FOLDER
# ==============================================================================
OUTPUT_FOLDER = "hasil_enkripsi"

if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)

# ==============================================================================
# LOGIKA MATEMATIKA (INTI - SESUAI SLIDE 16)
# ==============================================================================

def logistic_map_generator(a, x0, n):
    """Membangkitkan deret chaotic float."""
    chaos_values = []
    x = x0
    for _ in range(n):
        x = a * x * (1 - x)
        chaos_values.append(x)
    return chaos_values

def get_keystream(chaos_values):
    """Konversi nilai chaos menjadi integer 0-255."""
    keystream = []
    for val in chaos_values:
        k = int((val * (10**10)) % 256)
        keystream.append(k)
    return keystream

def get_permutation_indices(chaos_values):
    """Mendapatkan urutan index untuk permutasi."""
    indexed_chaos = list(enumerate(chaos_values))
    sorted_indices = sorted(indexed_chaos, key=lambda x: x[1])
    new_order = [item[0] for item in sorted_indices]
    return new_order

def apply_permutation(text, indices):
    """Mengacak posisi karakter teks."""
    return ''.join([text[i] for i in indices])

def apply_inverse_permutation(permuted_text, indices):
    """Mengembalikan posisi karakter ke semula."""
    n = len(permuted_text)
    original_text_list = [''] * n
    for i, original_pos in enumerate(indices):
        original_text_list[original_pos] = permuted_text[i]
    return ''.join(original_text_list)

# ==============================================================================
# ANTARMUKA PENGGUNA (BERSIH & RAPI)
# ==============================================================================

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def header():
    clear_screen()
    print("========================================")
    print("   PROJECT SUPER ENKRIPSI (CHAOS)")
    print("========================================")

def input_kunci():
    """Helper input kunci agar kode lebih rapi"""
    try:
        a_input = input("   Nilai a (Default 3.9)  : ")
        x0_input = input("   Nilai x0 (Default 0.5) : ")
        a = float(a_input) if a_input else 3.9
        x0 = float(x0_input) if x0_input else 0.5
        return a, x0
    except ValueError:
        return None, None

def menu_enkripsi():
    print("\n[ MODE ENKRIPSI ]")
    plaintext = input("   Masukkan Teks : ")
    if not plaintext: return

    # Input Kunci
    a, x0 = input_kunci()
    if a is None:
        print("   [!] Error: a dan x0 harus angka.")
        return

    print("   Sedang memproses enkripsi...")
    time.sleep(0.5)

    # --- PROSES INTI ---
    n = len(plaintext)
    chaos_vals = logistic_map_generator(a, x0, n)
    keystream = get_keystream(chaos_vals)
    indices = get_permutation_indices(chaos_vals)

    # 1. Permutasi
    permuted_txt = apply_permutation(plaintext, indices)
    
    # 2. Substitusi (XOR)
    cipher_ints = []
    for i in range(n):
        val = ord(permuted_txt[i]) ^ keystream[i]
        cipher_ints.append(val)

    # --- SIMPAN FILE ---
    print("\n   [ PENYIMPANAN ]")
    default_name = "pesan.bin"
    filename = input(f"   Nama file (Default: {default_name}): ")
    if not filename: filename = default_name
    
    full_path = os.path.join(OUTPUT_FOLDER, filename)
    
    try:
        byte_data = bytearray(cipher_ints)
        with open(full_path, "wb") as f:
            f.write(byte_data)
        print(f"\n   [OK] Sukses! File tersimpan di: {full_path}")
    except Exception as e:
        print(f"   [!] Gagal menyimpan: {e}")

def menu_dekripsi():
    print("\n[ MODE DEKRIPSI ]")
    
    # List File Otomatis
    try:
        files = os.listdir(OUTPUT_FOLDER)
        if not files:
            print(f"   [!] Folder '{OUTPUT_FOLDER}' kosong.")
            return
        print(f"   File tersedia: {', '.join(files)}")
    except:
        pass

    filename = input("\n   Nama file target: ")
    if not filename: return
    
    full_path = os.path.join(OUTPUT_FOLDER, filename)
    
    if not os.path.exists(full_path):
        print(f"   [!] File tidak ditemukan.")
        return

    # Baca File
    try:
        with open(full_path, "rb") as f:
            cipher_ints = list(f.read())
    except Exception as e:
        print(f"   [!] Gagal membaca file: {e}")
        return

    # Input Kunci
    print("\n   Masukkan Kunci (Harus SAMA dengan Enkripsi)")
    a, x0 = input_kunci()
    if a is None: return

    print("   Sedang mendekripsi...")
    time.sleep(0.5)

    # --- PROSES INTI DEKRIPSI ---
    n = len(cipher_ints)
    chaos_vals = logistic_map_generator(a, x0, n)
    keystream = get_keystream(chaos_vals)
    indices = get_permutation_indices(chaos_vals)
    
    # 1. Invers Substitusi
    dec_permuted_chars = []
    for i in range(n):
        val = cipher_ints[i] ^ keystream[i]
        dec_permuted_chars.append(chr(val))
    dec_permuted_txt = ''.join(dec_permuted_chars)
    
    # 2. Invers Permutasi
    final_plaintext = apply_inverse_permutation(dec_permuted_txt, indices)
    
    print("\n" + "="*40)
    print("   HASIL DEKRIPSI:")
    print(f"   >> {final_plaintext}")
    print("="*40)

def main():
    while True:
        header()
        print("1. Enkripsi (Simpan File)")
        print("2. Dekripsi (Baca File)")
        print("3. Keluar")
        
        pilihan = input("\nPilih (1-3): ")
        
        if pilihan == '1':
            menu_enkripsi()
        elif pilihan == '2':
            menu_dekripsi()
        elif pilihan == '3':
            print("\nTerima kasih.")
            break
        
        input("\nTekan Enter untuk kembali...")

if __name__ == "__main__":
    main()