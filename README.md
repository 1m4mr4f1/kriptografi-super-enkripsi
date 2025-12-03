🔐 ChaosCrypt: Super Enkripsi (Chaos Logistic Map)

Project ini adalah implementasi Super Enkripsi yang menggabungkan teknik Permutasi (Pengacakan Posisi) dan Substitusi (XOR) menggunakan pembangkit bilangan acak dari teori Chaos (Logistic Map).

Project ini dirancang untuk memenuhi tugas mata kuliah Kriptografi, lengkap dengan aplikasi enkripsi berbasis file dan skrip pembuktian matematis otomatis ke Excel.

🌟 Fitur Utama

Super Enkripsi 2 Lapis:

Layer 1: Permutasi (Mengacak posisi karakter berdasarkan urutan nilai Chaos).

Layer 2: Substitusi (Operasi XOR antara karakter terpermutasi dengan Keystream).

Chaotic System (Logistic Map): Menggunakan rumus $x_{n+1} = a \cdot x_n(1-x_n)$ yang sangat sensitif terhadap kunci awal ($a$ dan $x_0$).

File System Handling: Hasil enkripsi disimpan aman dalam file biner (.bin), mengatasi masalah karakter non-printable (ASCII hantu) pada terminal.

Auto Excel Proof: Script khusus untuk menjamin validitas algoritma dengan membuat file Excel berisi rumus pembuktian otomatis.

Dynamic Range Excel: File pembuktian Excel otomatis menyesuaikan rumus jika panjang teks berubah (mendukung hingga 15 karakter).

📂 Struktur Folder

├── hasil_enkripsi/         # Folder otomatis untuk menyimpan file .bin
├── main.py                 # Program Utama (Enkripsi & Dekripsi)
├── pembuktian_excel.py     # Script Generator Pembuktian Excel
└── README.md               # Dokumentasi Project


🚀 Cara Menjalankan

Prasyarat

Project ini membutuhkan library xlsxwriter untuk membuat file pembuktian Excel.

pip install xlsxwriter


1. Menjalankan Aplikasi Enkripsi (main.py)

Program ini adalah antarmuka utama untuk mengenkripsi dan mendekripsi pesan.

python main.py


Pilih menu Enkripsi untuk mengunci pesan dan menyimpannya ke folder hasil_enkripsi.

Pilih menu Dekripsi untuk membaca file .bin dan mengembalikannya menjadi teks asli.

2. Membuat Pembuktian Excel (pembuktian_excel.py)

Script ini akan men-generate file .xlsx yang berisi simulasi perhitungan langkah-demi-langkah.

python pembuktian_excel.py


Setelah dijalankan, buka file Pembuktian_Super_Enkripsi.xlsx yang muncul. Kamu bisa mengubah nilai a, x0, dan Teks Asli langsung di Excel untuk melihat perubahan rumusnya secara real-time.

🧠 Konsep Algoritma

Pembangkitan Kunci (Chaos)

Menggunakan Logistic Map dengan parameter:

$a$ (Alpha): Konstanta kontrol (Default: 3.9).

$x_0$ (Initial Condition): Benih awal (Default: 0.5).

Deret Chaos yang dihasilkan digunakan untuk:

Menentukan indeks baru untuk pengacakan posisi huruf (Permutasi).

Dikonversi menjadi Integer (0-255) sebagai kunci dinamis untuk operasi XOR.

Skema Enkripsi

$$Plaintext \xrightarrow{Permutasi} TeksAcak \xrightarrow{XOR \oplus Key} Ciphertext$$

Skema Dekripsi

$$Ciphertext \xrightarrow{XOR \oplus Key} TeksAcak \xrightarrow{Invers Permutasi} Plaintext$$

📝 Catatan Penting

Pada file Excel pembuktian, jika Anda melihat beberapa kolom di baris bawah kosong, itu bukan error. Script menggunakan logika Dynamic Range:

Jika teks input pendek (misal 4 huruf), baris ke-5 dst akan otomatis dikosongkan agar rapi.

Jika teks input panjang, baris tersebut akan otomatis terisi rumus.

👤 Author

Muhammad Imam Rafi - Mahasiswa Teknik Informatika (UDINUS)

Dibuat untuk keperluan tugas Kriptografi - Pertemuan 9.