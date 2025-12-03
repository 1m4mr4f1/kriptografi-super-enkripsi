import xlsxwriter
import os

# Konfigurasi
FILENAME_EXCEL = 'Pembuktian_Super_Enkripsi.xlsx'
MAX_CHARS = 15  # Maksimal karakter yang didukung
TEXT_DEFAULT = "IMAM" # Contoh default
A_VAL = 3.9
X0_VAL = 0.5

workbook = xlsxwriter.Workbook(FILENAME_EXCEL)
worksheet = workbook.add_worksheet("Pembuktian")

# Format Style (Warna-warni agar cantik)
header_format = workbook.add_format({'bold': True, 'bg_color': '#D7E4BC', 'border': 1, 'align': 'center', 'valign': 'vcenter'})
input_label_format = workbook.add_format({'bold': True, 'bg_color': '#E0E0E0', 'border': 1})
input_value_format = workbook.add_format({'bg_color': '#FFFF00', 'border': 1, 'bold': True})
formula_format = workbook.add_format({'border': 1})
center_format = workbook.add_format({'border': 1, 'align': 'center'})
empty_format = workbook.add_format({'border': 1, 'bg_color': '#F2F2F2'}) # Untuk baris kosong

# Lebarkan kolom agar rapi
worksheet.set_column('A:A', 8)  # Index
worksheet.set_column('B:C', 15) # Chaos & Keystream
worksheet.set_column('D:D', 15) # Ranking
worksheet.set_column('E:I', 12) # Huruf & Cipher

# --- BAGIAN 1: INPUT PARAMETER ---
worksheet.merge_range('A1:B1', 'PARAMETER INPUT', header_format)
worksheet.write('A2', 'Nilai a', input_label_format)
worksheet.write('B2', A_VAL, input_value_format)
worksheet.write('A3', 'Nilai x0', input_label_format)
worksheet.write('B3', X0_VAL, input_value_format)
worksheet.write('A4', 'Teks Asli', input_label_format)
worksheet.write_string('B4', TEXT_DEFAULT, input_value_format)

# --- BAGIAN 2: HEADER TABEL ---
headers = [
    "Index (i)", "Chaos (x)", "Keystream (K)", "Urutan (Ranking)", 
    "Huruf Asli", "Huruf Permutasi", "ASCII (P)", "Cipher (C)", "Karakter Akhir"
]

row_header = 6 # Baris ke-7 di Excel (index 6)
for col, h in enumerate(headers):
    worksheet.write(row_header, col, h, header_format)

# --- BAGIAN 3: GENERATE RUMUS DINAMIS ---
# Data dimulai dari baris ke-8 (index 7)
row_data_start = row_header + 1
excel_row_start = row_data_start + 1 # Untuk referensi string Excel (mulai dari 1)

# PENTING: Range Dinamis menggunakan OFFSET berdasarkan Panjang Teks (LEN($B$4))
# Ini agar ranking permutasi hanya menghitung huruf yang ada, bukan sisa baris kosong.
chaos_dynamic_range = f"OFFSET($B${excel_row_start}, 0, 0, LEN($B$4), 1)"
huruf_asli_range = f"OFFSET($E${excel_row_start}, 0, 0, LEN($B$4), 1)"

for i in range(MAX_CHARS):
    row = row_data_start + i
    excel_row = row + 1
    
    # Kondisi IF agar sel terlihat kosong jika index melebihi panjang teks
    # IF(Index < LEN($B$4), Hitung, Kosong)
    if_valid = f'IF($A{excel_row} < LEN($B$4),'
    end_valid = ', "")'

    # 1. Index (0, 1, 2...)
    # Tampilkan angka hanya jika masih dalam jangkauan panjang teks, atau tampilkan semua untuk index
    # Agar rapi, kita tampilkan semua index 0-14 tapi diberi warna beda nanti
    worksheet.write(row, 0, i, center_format)
    
    # 2. Chaos (x)
    # Rumus Chaos tetap berjalan untuk semua baris (meski teks pendek) agar tabel penuh
    if i == 0:
        formula_chaos = f"=$B$2*$B$3*(1-$B$3)"
    else:
        formula_chaos = f"=$B$2*B{excel_row-1}*(1-B{excel_row-1})"
    worksheet.write_formula(row, 1, formula_chaos, formula_format)
    
    # 3. Keystream (K)
    formula_key = f"=MOD(INT(B{excel_row}*10^10), 256)"
    worksheet.write_formula(row, 2, formula_key, center_format)
    
    # 4. Ranking / Urutan Permutasi (DINAMIS)
    # Hanya hitung jika baris ini valid untuk teks tersebut
    # Menggunakan range dinamis chaos_dynamic_range agar sortingnya benar
    formula_rank = f"{if_valid} MATCH(SMALL({chaos_dynamic_range}, A{excel_row}+1), {chaos_dynamic_range}, 0)-1{end_valid}"
    worksheet.write_formula(row, 3, formula_rank, center_format)
    
    # 5. Huruf Asli
    formula_huruf = f"{if_valid} MID($B$4, A{excel_row}+1, 1){end_valid}"
    worksheet.write_formula(row, 4, formula_huruf, center_format)
    
    # 6. Huruf Permutasi
    # Mengambil dari range dinamis Huruf Asli berdasarkan Ranking
    # Perhatikan +1 pada INDEX karena Excel index mulai dari 1
    formula_perm = f"{if_valid} INDEX({huruf_asli_range}, D{excel_row}+1){end_valid}"
    worksheet.write_formula(row, 5, formula_perm, center_format)
    
    # 7. ASCII (P)
    formula_ascii = f"{if_valid} CODE(F{excel_row}){end_valid}"
    worksheet.write_formula(row, 6, formula_ascii, center_format)
    
    # 8. Cipher (C) - XOR
    formula_xor = f"{if_valid} BITXOR(G{excel_row}, C{excel_row}){end_valid}"
    worksheet.write_formula(row, 7, formula_xor, center_format)
    
    # 9. Karakter Akhir
    formula_char = f"{if_valid} CHAR(H{excel_row}){end_valid}"
    worksheet.write_formula(row, 8, formula_char, center_format)

workbook.close()
print(f"[SUKSES] File '{FILENAME_EXCEL}' berhasil dibuat.")
print(f"File ini mendukung hingga {MAX_CHARS} karakter dan otomatis menyesuaikan panjang input.")