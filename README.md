# Sistem Kasir & Manajemen Antrean Dapur "Warkop Walikota"

**Proyek Akhir Kelompok — Mata Kuliah Struktur Data (Python)**  
**Kelompok:** Kelompok 5  
**Nama Repositori:** `Strukdat-Kelompok5-WarkopWalikota`

Aplikasi kasir dan manajemen antrean dapur berbasis terminal (CLI) yang dibangun menggunakan **Python OOP (`class` & `Node`) secara manual dari nol** (*from scratch*) tanpa fungsi atau struktur data instan bawaan Python sebagai pengganti ADT.

---

## Pembagian Tugas Anggota (Tim 3 Orang)

| Anggota | Peran | Modul yang Dikerjakan | Struktur Data / Algoritma | Prefix Class & Method | File / Rentang Baris |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Putri** | Katalog & Undo | Modul 1 + Modul 3 Bagian A | Singly Linked List (`putri_reverse_list`) & Stack Manual (Undo) | `Putri` / `putri_` | `warkop_walikota_kelompok5.py` (baris 94–338) |
| **Musdalipa** | Dapur & Riwayat Struk | Modul 2 + Modul 3 Bagian B | Priority Queue (pesanan ke-3 masuk depan) & Doubly Linked List (Struk `prev`/`next`) | `Musdalipa` / `musdalipa_` | `warkop_walikota_kelompok5.py` (baris 339–591) |
| **Aisyah** | Analitik & Laporan | Modul 4 | Quick Sort Manual (Kode Menu Asc & Omzet Terbesar Desc) + File I/O `.txt` | `Aisyah` / `aisyah_` | `warkop_walikota_kelompok5.py` (baris 592–783) |

---

## Spesifikasi Algoritma Kelompok 5 (Tabel 4)

- **Modul 1 (Katalog Menu):** Singly Linked List dengan pointer `head`, `tail`, dan `next`; mendukung tambah menu, cari menu, pengurangan/pengembalian stok *real-time*, serta pembalikan urutan node secara *in-place* (`putri_reverse_list()`).
- **Modul 2 (Antrean Dapur):** Priority Queue berbasis Linked List (`head` & `tail`); setiap 3 pesanan masuk (`total_masuk % 3 == 0`), pesanan ke-3 otomatis ditempatkan di paling depan (`head`).
- **Modul 3 (Undo & Riwayat Struk):**
  - Bagian A: Stack manual (LIFO) berbasis pointer `top` untuk `push` item dan `pop` Undo sekaligus mengembalikan stok ke katalog.
  - Bagian B: Doubly Linked List (`prev`, `next`, `current`) untuk menyimpan struk lunas dan navigasi maju/mundur/lompat ke awal atau akhir.
- **Modul 4 (Sorting & Laporan Tutup Kasir):** Quick Sort rekursif manual (partisi & swap dengan pivot elemen terakhir) untuk mengurutkan menu berdasarkan **Kode Menu Ascending** dan mengurutkan transaksi berdasarkan **Omzet Terbesar (Descending)**, lalu menuliskan rekap ke `laporan_warkop_walikota.txt`.

---

## Data Master Menu Awal

| Kode | Nama Menu | Kategori | Harga Satuan | Stok Awal |
| :---: | :--- | :--- | :--- | :--- |
| 104 | Kopi Susu Gula Aren | Minuman | Rp 15.000 | 10 porsi |
| 102 | Es Teh Tarik | Minuman | Rp 12.000 | 8 porsi |
| 107 | Pisang Epe Cokelat Keju | Makanan | Rp 18.000 | 5 porsi |
| 101 | Jalangkote (isi 3) | Makanan | Rp 10.000 | 12 porsi |

---

## Fitur Menu Utama Program (CLI)

1. Lihat Katalog Menu
2. Kelola Katalog Menu (Tambah / Cari / Reverse List)
3. Transaksi Kasir & Buat Pesanan Baru (Stack Undo → Queue & Struk DLL)
4. Manajemen Antrean Dapur (Tampilkan / Peek / Dequeue — Pesanan ke-3 Prioritas Depan)
5. Navigasi Riwayat Struk (Maju / Mundur / Awal / Akhir / Ringkasan)
6. Urutkan Daftar Menu (Quick Sort: Kode Menu Asc)
7. TUTUP KASIR & Simpan Laporan (`laporan_warkop_walikota.txt`)

---

## Cara Menjalankan Program

Pastikan Python 3 sudah terpasang, lalu jalankan perintah berikut di terminal:

```bash
python warkop_walikota_kelompok5.py
```

Setelah menjalankan menu **7. TUTUP KASIR**, rekap laporan akan otomatis tersimpan ke file `laporan_warkop_walikota.txt` di folder yang sama.

---

## Kepatuhan Batasan Sintaks Struktur Data

- [x] Tidak menggunakan `import` (library eksternal maupun bawaan)
- [x] Tidak menggunakan `list.sort()` maupun `sorted()`
- [x] Tidak menggunakan `dict` (`{}`), `set()`, `collections.deque`, `queue.Queue`, maupun `list.pop(0)`
- [x] Seluruh `class` dan method modul diawali prefix nama panggilan anggota (`Putri`/`putri_`, `Musdalipa`/`musdalipa_`, `Aisyah`/`aisyah_`)
- [x] Komentar pembagian modul tercantum di bagian paling atas file `warkop_walikota_kelompok5.py`

---

## Video Presentasi & Live-Edit Silang

- **Link YouTube:** [Tonton Video Presentasi Kelompok 5](https://youtu.be/tRgXwvjjucw?is=Vkh5C-85_v7YLboG)
- **URL:** https://youtu.be/tRgXwvjjucw?is=Vkh5C-85_v7YLboG
