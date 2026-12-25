# ==============================================================================
# PROYEK AKHIR KELOMPOK — MATA KULIAH STRUKTUR DATA (PYTHON)
# SISTEM KASIR & MANAJEMEN ANTREAN DAPUR "WARKOP WALIKOTA"
# ==============================================================================
# KELOMPOK 5 — SPESIFIKASI ALGORITMA (TABEL 4):
#   - Modul 1 (Katalog Menu)  : Singly Linked List + reverse_list()
#   - Modul 2 (Antrean Dapur) : Priority Queue (setiap pesanan ke-3 masuk depan)
#   - Modul 3 (Undo & Struk)  : Stack Manual (Undo) & Doubly Linked List (Struk)
#   - Modul 4 (Sorting & I/O) : Quick Sort (Menu Kode Asc & Omzet Terbesar)
#
# PEMBAGIAN MODUL ANGGOTA (TIM 3 ORANG):
#   - Putri (Katalog & Undo)             : Modul 1 + Modul 3 Bagian A (prefix: Putri / putri_)
#   - Musdalipa (Dapur & Riwayat Struk)  : Modul 2 + Modul 3 Bagian B (prefix: Musdalipa / musdalipa_)
#   - Aisyah (Analitik & Laporan)       : Modul 4 (prefix: Aisyah / aisyah_)
# ==============================================================================


# ==============================================================================
# FUNGSI BANTU FORMAT & INPUT CLI (UMUM)
# ==============================================================================

def format_rupiah(nominal):
    """Memformat angka bulat menjadi string Rupiah tanpa library eksternal."""
    negatif = nominal < 0
    angka = -nominal if negatif else nominal
    teks = str(angka)
    hasil = ""
    hitung = 0
    i = len(teks) - 1
    while i >= 0:
        if hitung > 0 and hitung % 3 == 0:
            hasil = "." + hasil
        hasil = teks[i] + hasil
        hitung += 1
        i -= 1
    if negatif:
        return "-Rp " + hasil
    return "Rp " + hasil


def input_int(pesan, minimal=None, maksimal=None):
    """Meminta input bilangan bulat valid dari pengguna."""
    while True:
        mentah = input(pesan).strip()
        if mentah == "":
            print("[!] Input tidak boleh kosong.")
            continue
        valid = True
        idx = 0
        if mentah[0] == "-":
            if len(mentah) == 1:
                valid = False
            idx = 1
        while idx < len(mentah) and valid:
            if mentah[idx] < "0" or mentah[idx] > "9":
                valid = False
            idx += 1
        if not valid:
            print("[!] Harap masukkan angka bulat yang valid.")
            continue
        nilai = int(mentah)
        if minimal is not None and nilai < minimal:
            print(f"[!] Nilai minimal adalah {minimal}.")
            continue
        if maksimal is not None and nilai > maksimal:
            print(f"[!] Nilai maksimal adalah {maksimal}.")
            continue
        return nilai


def input_teks_wajib(pesan):
    """Meminta input teks non-kosong dari pengguna."""
    while True:
        nilai = input(pesan).strip()
        if nilai == "":
            print("[!] Input tidak boleh kosong.")
            continue
        return nilai


def input_kategori():
    """Meminta pilihan kategori menu: Minuman atau Makanan."""
    while True:
        print("Pilih Kategori: [1] Minuman  [2] Makanan")
        pilih = input("Pilihan kategori (1/2): ").strip()
        if pilih == "1":
            return "Minuman"
        if pilih == "2":
            return "Makanan"
        print("[!] Pilihan tidak valid. Ketik 1 atau 2.")


# ==============================================================================
# MODUL 1 & MODUL 3 BAGIAN A — PUTRI
# Modul 1  : Katalog Menu & Stok via Singly Linked List (+ reverse_list)
# Modul 3A : Fitur Undo Item via Stack Manual
# ==============================================================================

class PutriMenuNode:
    """Node Singly Linked List untuk menyimpan data satu item menu."""

    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None


class PutriMenuLinkedList:
    """Singly Linked List manual untuk Katalog Menu & Stok Warkop Walikota."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.putri_inisialisasi_menu_awal()

    def putri_inisialisasi_menu_awal(self):
        """Memuat 4 data master menu awal ke dalam Singly Linked List."""
        self.putri_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10)
        self.putri_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 8)
        self.putri_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5)
        self.putri_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 12)
     

    def putri_cari_menu(self, kode):
        """Mencari node menu berdasarkan kode secara linear traversal."""
        curr = self.head
        while curr is not None:
            if curr.kode == kode:
                return curr
            curr = curr.next
        return None

    def putri_tambah_menu(self, kode, nama, kategori, harga, stok):
        """Menambahkan node menu baru di akhir Singly Linked List."""
        if self.putri_cari_menu(kode) is not None:
            return False
        node_baru = PutriMenuNode(kode, nama, kategori, harga, stok)
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            self.tail.next = node_baru
            self.tail = node_baru
        return True

    def putri_kurangi_stok(self, kode, jumlah):
        """Mengurangi stok menu secara real-time saat kasir memasukkan item."""
        node = self.putri_cari_menu(kode)
        if node is None or jumlah <= 0 or node.stok < jumlah:
            return False
        node.stok -= jumlah
        return True

    def putri_kembalikan_stok(self, kode, jumlah):
        """Mengembalikan stok menu saat item dibatalkan (Undo / batal pesan)."""
        node = self.putri_cari_menu(kode)
        if node is None or jumlah <= 0:
            return False
        node.stok += jumlah
        return True

    def putri_reverse_list(self):
        """
        [KHUSUS KELOMPOK 5]
        Membalik urutan seluruh node katalog secara in-place
        menggunakan tiga pointer: prev, curr, dan next_node.
        """
        if self.head is None or self.head.next is None:
            return
        prev = None
        curr = self.head
        self.tail = self.head
        while curr is not None:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        self.head = prev

    def putri_hitung_jumlah_menu(self):
        """Menghitung total node menu di dalam Linked List."""
        hitung = 0
        curr = self.head
        while curr is not None:
            hitung += 1
            curr = curr.next
        return hitung

    def putri_tampilkan_katalog(self):
        """Menampilkan seluruh katalog menu dari head hingga tail."""
        print("\n" + "=" * 72)
        print("KATALOG MENU WARKOP WALIKOTA (SINGLY LINKED LIST - KELOMPOK 5)")
        print("=" * 72)
        if self.head is None:
            print("(Katalog menu kosong)")
            print("=" * 72)
            return
        print(f"{'Kode':<6} {'Nama Menu':<26} {'Kategori':<10} {'Harga':<14} {'Stok':<6}")
        print("-" * 72)
        curr = self.head
        while curr is not None:
            status_stok = f"{curr.stok} porsi" if curr.stok > 0 else "HABIS (0)"
            print(
                f"{curr.kode:<6} {curr.nama:<26} {curr.kategori:<10} "
                f"{format_rupiah(curr.harga):<14} {status_stok:<6}"
            )
            curr = curr.next
        print("=" * 72)


class PutriUndoNode:
    """Node Stack manual untuk menyimpan satu baris item pesanan yang diinput."""

    def __init__(self, kode_menu, nama_menu, kategori, harga_satuan, jumlah):
        self.kode_menu = kode_menu
        self.nama_menu = nama_menu
        self.kategori = kategori
        self.harga_satuan = harga_satuan
        self.jumlah = jumlah
        self.subtotal = harga_satuan * jumlah
        self.next = None


class PutriUndoStack:
    """Stack manual (LIFO) berbasis pointer top untuk fitur Undo item kasir."""

    def __init__(self):
        self.top = None
        self.size = 0

    def putri_is_empty(self):
        """Memeriksa apakah stack keranjang kosong."""
        return self.top is None

    def putri_push_item(self, katalog, kode_menu, jumlah):
        """
        Memvalidasi stok, mengurangi stok di katalog secara real-time,
        lalu mendorong item ke puncak Stack (push).
        """
        menu = katalog.putri_cari_menu(kode_menu)
        if menu is None:
            return False, "Kode menu tidak ditemukan."
        if jumlah <= 0:
            return False, "Jumlah porsi harus lebih dari 0."
        if menu.stok < jumlah:
            return False, f"Stok tidak cukup. Sisa stok {menu.nama}: {menu.stok} porsi."
        if not katalog.putri_kurangi_stok(kode_menu, jumlah):
            return False, "Gagal mengurangi stok menu."
        node_baru = PutriUndoNode(
            menu.kode, menu.nama, menu.kategori, menu.harga, jumlah
        )
        node_baru.next = self.top
        self.top = node_baru
        self.size += 1
        return True, (
            f"Berhasil tambah: {menu.nama} x{jumlah} "
            f"({format_rupiah(node_baru.subtotal)})."
        )

    def putri_pop_undo(self, katalog):
        """
        Mengeluarkan item terakhir dari puncak Stack (pop) dan
        mengembalikan stoknya ke katalog menu.
        """
        if self.top is None:
            return None
        node_keluar = self.top
        self.top = self.top.next
        node_keluar.next = None
        self.size -= 1
        katalog.putri_kembalikan_stok(node_keluar.kode_menu, node_keluar.jumlah)
        return node_keluar

    def putri_hitung_total_harga(self):
        """Menghitung total harga seluruh item di dalam stack keranjang."""
        total = 0
        curr = self.top
        while curr is not None:
            total += curr.subtotal
            curr = curr.next
        return total

    def putri_hitung_total_porsi(self):
        """Menghitung total porsi seluruh item di dalam stack keranjang."""
        total_porsi = 0
        curr = self.top
        while curr is not None:
            total_porsi += curr.jumlah
            curr = curr.next
        return total_porsi

    def putri_tampilkan_keranjang(self):
        """Menampilkan isi stack keranjang dari puncak (item terbaru) ke bawah."""
        print("\n--- KERANJANG PESANAN AKTIF (STACK TOP -> BOTTOM) ---")
        if self.top is None:
            print("(Keranjang masih kosong)")
            return
        curr = self.top
        urutan = 1
        while curr is not None:
            label_top = " <-- TOP (akan di-Undo jika pilih Undo)" if urutan == 1 else ""
            print(
                f"{urutan}. [{curr.kode_menu}] {curr.nama_menu} ({curr.kategori}) "
                f"x{curr.jumlah} = {format_rupiah(curr.subtotal)}{label_top}"
            )
            curr = curr.next
            urutan += 1
        print(
            f"Total Porsi: {self.putri_hitung_total_porsi()} | "
            f"Total Tagihan: {format_rupiah(self.putri_hitung_total_harga())}"
        )

    def putri_ekspor_dan_kosongkan(self):
        """
        Mengonversi isi Stack menjadi Singly Linked List MusdalipaItemNode
        dalam urutan input asli, lalu mengosongkan stack.
        """
        head_item = None
        while self.top is not None:
            node_stack = self.top
            self.top = self.top.next
            node_stack.next = None
            item_baru = MusdalipaItemNode(
                node_stack.kode_menu,
                node_stack.nama_menu,
                node_stack.kategori,
                node_stack.harga_satuan,
                node_stack.jumlah,
            )
            item_baru.next = head_item
            head_item = item_baru
        self.size = 0
        return head_item


# ==============================================================================
# MODUL 2 & MODUL 3 BAGIAN B — MUSDALIPA
# Modul 2  : Antrean Dapur (Setiap 3 pesanan masuk, pesanan ke-3 masuk depan)
# Modul 3B : Riwayat Struk via Doubly Linked List (prev & next)
# ==============================================================================

class MusdalipaItemNode:
    """Node Linked List untuk menyimpan rincian item dalam satu pesanan/struk."""

    def __init__(self, kode_menu, nama_menu, kategori, harga_satuan, jumlah):
        self.kode_menu = kode_menu
        self.nama_menu = nama_menu
        self.kategori = kategori
        self.harga_satuan = harga_satuan
        self.jumlah = jumlah
        self.subtotal = harga_satuan * jumlah
        self.next = None


class MusdalipaPesanan:
    """Objek data transaksi pesanan pelanggan."""

    def __init__(self, nomor_struk, nama_pelanggan, items_head, total_porsi, total_harga):
        self.nomor_struk = nomor_struk
        self.nama_pelanggan = nama_pelanggan
        self.items_head = items_head
        self.total_porsi = total_porsi
        self.total_harga = total_harga
        self.status_dapur = "Menunggu di Dapur"
        self.keterangan_antrean = "Reguler"


class MusdalipaQueueNode:
    """Node Linked List untuk Antrean Dapur."""

    def __init__(self, pesanan):
        self.pesanan = pesanan
        self.next = None


class MusdalipaAntreanDapur:
    """
    [KHUSUS KELOMPOK 5]
    Priority Queue berbasis Linked List (head & tail):
    Setiap 3 pesanan masuk (total_masuk % 3 == 0), pesanan ke-3 otomatis
    ditempatkan di paling depan (head) agar diproses lebih dulu.
    """

    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0
        self.total_masuk = 0

    def musdalipa_is_empty(self):
        """Memeriksa apakah antrean dapur kosong."""
        return self.head is None

    def musdalipa_enqueue(self, pesanan):
        """Memasukkan pesanan; setiap pesanan ke-3 masuk ke head (paling depan)."""
        self.total_masuk += 1
        node_baru = MusdalipaQueueNode(pesanan)
        is_ketiga = (self.total_masuk % 3 == 0)
        pesanan.keterangan_antrean = (
            f"PRIORITAS (Pesanan ke-{self.total_masuk}, kelipatan 3)"
            if is_ketiga
            else f"Reguler (Pesanan ke-{self.total_masuk})"
        )

        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        elif is_ketiga:
            node_baru.next = self.head
            self.head = node_baru
        else:
            self.tail.next = node_baru
            self.tail = node_baru
        self.count += 1

    def musdalipa_dequeue(self):
        """Memproses dan mengeluarkan pesanan terdepan (head) dari antrean dapur."""
        if self.head is None:
            return None
        node_keluar = self.head
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        node_keluar.next = None
        self.count -= 1
        node_keluar.pesanan.status_dapur = "Selesai Disajikan"
        return node_keluar.pesanan

    def musdalipa_peek(self):
        """Melihat pesanan paling depan tanpa menghapusnya dari antrean."""
        if self.head is None:
            return None
        return self.head.pesanan

    def musdalipa_tampilkan_antrean(self):
        """Menampilkan seluruh antrean dapur dari head ke tail."""
        print("\n" + "=" * 72)
        print("ANTREAN DAPUR (KELOMPOK 5: SETIAP PESANAN KE-3 OTOMATIS PRIORITAS DEPAN)")
        print("=" * 72)
        if self.head is None:
            print("(Antrean dapur kosong)")
            print("=" * 72)
            return
        curr = self.head
        posisi = 1
        while curr is not None:
            p = curr.pesanan
            print(
                f"{posisi}. Struk #{p.nomor_struk} | Pelanggan: {p.nama_pelanggan} | "
                f"Total: {p.total_porsi} porsi ({format_rupiah(p.total_harga)}) | "
                f"[{p.keterangan_antrean}]"
            )
            item_curr = p.items_head
            while item_curr is not None:
                print(f"     - {item_curr.nama_menu} x{item_curr.jumlah}")
                item_curr = item_curr.next
            curr = curr.next
            posisi += 1
        print("=" * 72)


class MusdalipaStrukNode:
    """Node Doubly Linked List (prev & next) untuk menyimpan riwayat struk lunas."""

    def __init__(self, pesanan, uang_bayar, kembalian):
        self.pesanan = pesanan
        self.uang_bayar = uang_bayar
        self.kembalian = kembalian
        self.prev = None
        self.next = None


class MusdalipaRiwayatStrukDLL:
    """Doubly Linked List manual untuk menyimpan & menavigasi riwayat struk lunas."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.count = 0

    def musdalipa_is_empty(self):
        """Memeriksa apakah riwayat struk masih kosong."""
        return self.head is None

    def musdalipa_tambah_struk(self, pesanan, uang_bayar, kembalian):
        """Menambahkan struk baru di tail Doubly Linked List dan mengarahkan current ke tail."""
        node_baru = MusdalipaStrukNode(pesanan, uang_bayar, kembalian)
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            node_baru.prev = self.tail
            self.tail.next = node_baru
            self.tail = node_baru
        self.current = node_baru
        self.count += 1
        return node_baru

    def musdalipa_maju(self):
        """Menggeser pointer current maju (current = current.next)."""
        if self.current is None:
            return False, "Belum ada struk tersimpan."
        if self.current.next is None:
            return False, "Sudah berada di struk paling akhir (terbaru)."
        self.current = self.current.next
        return True, "Berhasil pindah ke struk berikutnya."

    def musdalipa_mundur(self):
        """Menggeser pointer current mundur (current = current.prev)."""
        if self.current is None:
            return False, "Belum ada struk tersimpan."
        if self.current.prev is None:
            return False, "Sudah berada di struk paling awal (terlama)."
        self.current = self.current.prev
        return True, "Berhasil pindah ke struk sebelumnya."

    def musdalipa_ke_awal(self):
        """Memindahkan pointer current ke head (struk pertama)."""
        if self.head is None:
            return False
        self.current = self.head
        return True

    def musdalipa_ke_akhir(self):
        """Memindahkan pointer current ke tail (struk terakhir)."""
        if self.tail is None:
            return False
        self.current = self.tail
        return True

    def musdalipa_tampilkan_struk_aktif(self):
        """Menampilkan detail lengkap struk yang sedang ditunjuk pointer current."""
        if self.current is None:
            print("\n(Belum ada riwayat struk lunas)")
            return
        node = self.current
        p = node.pesanan
        posisi_ke = 1
        cek = self.head
        while cek is not None and cek != node:
            posisi_ke += 1
            cek = cek.next

        print("\n" + "=" * 54)
        print(f"STRUK PEMBAYARAN WARKOP WALIKOTA ({posisi_ke} dari {self.count})")
        print("=" * 54)
        print(f"No. Struk   : #{p.nomor_struk}")
        print(f"Pelanggan   : {p.nama_pelanggan}")
        print(f"Jalur Dapur : {p.keterangan_antrean}")
        print(f"Status      : {p.status_dapur}")
        print("-" * 54)
        item = p.items_head
        while item is not None:
            print(
                f"- {item.nama_menu:<24} x{item.jumlah:<3} "
                f"{format_rupiah(item.subtotal):>16}"
            )
            item = item.next
        print("-" * 54)
        print(f"Total Porsi : {p.total_porsi} porsi")
        print(f"Total Harga : {format_rupiah(p.total_harga)}")
        print(f"Uang Bayar  : {format_rupiah(node.uang_bayar)}")
        print(f"Kembalian   : {format_rupiah(node.kembalian)}")
        print(f"Pointer Prev: {'Ada' if node.prev is not None else 'None'} | "
              f"Pointer Next: {'Ada' if node.next is not None else 'None'}")
        print("=" * 54)

    def musdalipa_tampilkan_ringkasan(self):
        """Menampilkan seluruh daftar ringkas struk dari head ke tail."""
        print("\n--- DAFTAR RINGKAS RIWAYAT STRUK (HEAD -> TAIL) ---")
        if self.head is None:
            print("(Belum ada struk tersimpan)")
            return
        curr = self.head
        nomor = 1
        while curr is not None:
            p = curr.pesanan
            penanda = " <-- AKTIF" if curr == self.current else ""
            print(
                f"{nomor}. Struk #{p.nomor_struk} | {p.nama_pelanggan} | "
                f"{p.total_porsi} porsi | {format_rupiah(p.total_harga)} | "
                f"{p.status_dapur}{penanda}"
            )
            curr = curr.next
            nomor += 1


# ==============================================================================
# MODUL 4 — AISYAH
# Sorting Manual (Quick Sort) & Rekap Laporan TUTUP KASIR ke File .txt
# ==============================================================================

class AisyahAnalitikLaporan:
    """
    [KHUSUS KELOMPOK 5]
    Menggunakan QUICK SORT manual dari nol:
    - Mengurutkan daftar menu berdasarkan Kode Menu Ascending.
    - Mengurutkan transaksi berdasarkan Omzet Terbesar (Descending).
    - Menyimpan rekap ke file 'laporan_warkop_walikota.txt'.
    """

    def aisyah_salin_menu_ke_array(self, katalog):
        """Menyalin node menu Linked List ke array pre-allocated manual."""
        jumlah = katalog.putri_hitung_jumlah_menu()
        arr = [None] * jumlah
        curr = katalog.head
        idx = 0
        while curr is not None and idx < jumlah:
            arr[idx] = curr
            curr = curr.next
            idx += 1
        return arr, jumlah

    def aisyah_salin_struk_ke_array(self, riwayat_dll):
        """Menyalin node struk DLL ke array pre-allocated manual."""
        jumlah = riwayat_dll.count
        arr = [None] * jumlah
        curr = riwayat_dll.head
        idx = 0
        while curr is not None and idx < jumlah:
            arr[idx] = curr
            curr = curr.next
            idx += 1
        return arr, jumlah

    def aisyah_partition_menu_kode(self, arr, low, high):
        """Partisi Quick Sort manual untuk Kode Menu Ascending."""
        pivot = arr[high].kode
        i = low - 1
        j = low
        while j < high:
            if arr[j].kode <= pivot:
                i += 1
                temp = arr[i]
                arr[i] = arr[j]
                arr[j] = temp
            j += 1
        temp = arr[i + 1]
        arr[i + 1] = arr[high]
        arr[high] = temp
        return i + 1

    def aisyah_quick_sort_menu_kode(self, arr, low, high):
        """Quick Sort rekursif manual: mengurutkan menu berdasarkan Kode Menu Asc."""
        if low < high:
            pi = self.aisyah_partition_menu_kode(arr, low, high)
            self.aisyah_quick_sort_menu_kode(arr, low, pi - 1)
            self.aisyah_quick_sort_menu_kode(arr, pi + 1, high)

    def aisyah_partition_omzet_terbesar(self, arr, low, high):
        """Partisi Quick Sort manual untuk Omzet Terbesar (Descending)."""
        pivot = arr[high].pesanan.total_harga
        i = low - 1
        j = low
        while j < high:
            if arr[j].pesanan.total_harga >= pivot:
                i += 1
                temp = arr[i]
                arr[i] = arr[j]
                arr[j] = temp
            j += 1
        temp = arr[i + 1]
        arr[i + 1] = arr[high]
        arr[high] = temp
        return i + 1

    def aisyah_quick_sort_omzet_terbesar(self, arr, low, high):
        """Quick Sort rekursif manual: mengurutkan transaksi dari omzet terbesar (Desc)."""
        if low < high:
            pi = self.aisyah_partition_omzet_terbesar(arr, low, high)
            self.aisyah_quick_sort_omzet_terbesar(arr, low, pi - 1)
            self.aisyah_quick_sort_omzet_terbesar(arr, pi + 1, high)

    def aisyah_urutkan_menu(self, katalog):
        """Menampilkan daftar menu terurut berdasarkan Kode Menu Asc (Quick Sort)."""
        arr, n = self.aisyah_salin_menu_ke_array(katalog)
        if n > 1:
            self.aisyah_quick_sort_menu_kode(arr, 0, n - 1)
        print("\n" + "=" * 72)
        print("MENU TERURUT: KODE MENU ASCENDING (QUICK SORT MANUAL - KELOMPOK 5)")
        print("=" * 72)
        if n == 0:
            print("(Katalog menu kosong)")
            print("=" * 72)
            return arr
        print(f"{'No':<4} {'Kode':<6} {'Nama Menu':<26} {'Kategori':<10} {'Harga':<14} {'Stok':<8}")
        print("-" * 72)
        i = 0
        while i < n:
            m = arr[i]
            print(
                f"{i + 1:<4} {m.kode:<6} {m.nama:<26} {m.kategori:<10} "
                f"{format_rupiah(m.harga):<14} {m.stok} porsi"
            )
            i += 1
        print("=" * 72)
        return arr

    def aisyah_urutkan_omzet(self, riwayat_dll):
        """Mengembalikan array struk terurut dari Omzet Terbesar (Quick Sort)."""
        arr, n = self.aisyah_salin_struk_ke_array(riwayat_dll)
        if n > 1:
            self.aisyah_quick_sort_omzet_terbesar(arr, 0, n - 1)
        return arr, n

    def aisyah_tutup_kasir(self, riwayat_dll, katalog, nama_file="laporan_warkop_walikota.txt"):
        """Menyusun rekap laporan urut Omzet Terbesar, mencetak, dan menulis ke file .txt."""
        arr_struk, jumlah_struk = self.aisyah_urutkan_omzet(riwayat_dll)
        arr_menu, jumlah_menu = self.aisyah_salin_menu_ke_array(katalog)
        if jumlah_menu > 1:
            self.aisyah_quick_sort_menu_kode(arr_menu, 0, jumlah_menu - 1)

        total_omzet = 0
        total_porsi_terjual = 0
        i = 0
        while i < jumlah_struk:
            total_omzet += arr_struk[i].pesanan.total_harga
            total_porsi_terjual += arr_struk[i].pesanan.total_porsi
            i += 1

        garis = "=" * 72
        subgaris = "-" * 72
        baris_laporan = ""
        baris_laporan += garis + "\n"
        baris_laporan += "LAPORAN TUTUP KASIR - WARKOP WALIKOTA (KELOMPOK 5)\n"
        baris_laporan += "Algoritma Sorting: Quick Sort Manual (Omzet Terbesar -> Terkecil)\n"
        baris_laporan += garis + "\n"
        baris_laporan += f"Total Transaksi Lunas : {jumlah_struk} transaksi\n"
        baris_laporan += f"Total Porsi Terjual   : {total_porsi_terjual} porsi\n"
        baris_laporan += f"Total Omzet Harian    : {format_rupiah(total_omzet)}\n"
        baris_laporan += subgaris + "\n"
        baris_laporan += "DAFTAR TRANSAKSI (DIURUTKAN DARI OMZET TERBESAR):\n"
        baris_laporan += subgaris + "\n"

        if jumlah_struk == 0:
            baris_laporan += "(Belum ada transaksi lunas pada shift ini)\n"
        else:
            i = 0
            while i < jumlah_struk:
                s = arr_struk[i]
                p = s.pesanan
                baris_laporan += (
                    f"{i + 1}. Struk #{p.nomor_struk} | {p.nama_pelanggan} | "
                    f"{p.total_porsi} porsi | Omzet: {format_rupiah(p.total_harga)} | "
                    f"Status: {p.status_dapur}\n"
                )
                item = p.items_head
                while item is not None:
                    baris_laporan += (
                        f"     - {item.nama_menu} x{item.jumlah} "
                        f"({format_rupiah(item.subtotal)})\n"
                    )
                    item = item.next
                i += 1

        baris_laporan += subgaris + "\n"
        baris_laporan += "SISA STOK KATALOG MENU (URUT KODE MENU ASC):\n"
        baris_laporan += subgaris + "\n"
        if jumlah_menu == 0:
            baris_laporan += "(Katalog menu kosong)\n"
        else:
            i = 0
            while i < jumlah_menu:
                m = arr_menu[i]
                baris_laporan += (
                    f"- [{m.kode}] {m.nama} ({m.kategori}) | "
                    f"{format_rupiah(m.harga)} | Sisa Stok: {m.stok} porsi\n"
                )
                i += 1
        baris_laporan += garis + "\n"

        with open(nama_file, "w", encoding="utf-8") as file_out:
            file_out.write(baris_laporan)

        print("\n" + baris_laporan)
        print(f"[OK] Laporan berhasil disimpan ke file '{nama_file}'.")
        return baris_laporan


# ==============================================================================
# ANTARMUKA CLI & ALUR PROGRAM UTAMA
# ==============================================================================

def menu_kelola_katalog(katalog):
    """Sub-menu pengelolaan katalog menu (Modul 1)."""
    while True:
        print("\n--- KELOLA KATALOG MENU (MODUL 1 - KELOMPOK 5) ---")
        print("1. Tampilkan Katalog Menu")
        print("2. Tambah Menu Baru")
        print("3. Cari Menu Berdasarkan Kode")
        print("4. Balik Urutan Node Katalog (reverse_list)")
        print("0. Kembali ke Menu Utama")
        pilih = input("Pilih aksi: ").strip()

        if pilih == "1":
            katalog.putri_tampilkan_katalog()
        elif pilih == "2":
            kode = input_int("Masukkan kode menu (angka): ", 1)
            if katalog.putri_cari_menu(kode) is not None:
                print(f"[!] Kode menu {kode} sudah terdaftar.")
                continue
            nama = input_teks_wajib("Masukkan nama menu: ")
            kategori = input_kategori()
            harga = input_int("Masukkan harga satuan (Rp): ", 1)
            stok = input_int("Masukkan stok awal: ", 0)
            katalog.putri_tambah_menu(kode, nama, kategori, harga, stok)
            print(f"[OK] Menu '{nama}' berhasil ditambahkan.")
        elif pilih == "3":
            kode = input_int("Masukkan kode menu yang dicari: ", 1)
            hasil = katalog.putri_cari_menu(kode)
            if hasil is None:
                print(f"[!] Menu dengan kode {kode} tidak ditemukan.")
            else:
                print(
                    f"[Ditemukan] [{hasil.kode}] {hasil.nama} ({hasil.kategori}) | "
                    f"Harga: {format_rupiah(hasil.harga)} | Stok: {hasil.stok} porsi"
                )
        elif pilih == "4":
            katalog.putri_reverse_list()
            print("[OK] Urutan node katalog berhasil dibalik (reverse_list).")
            katalog.putri_tampilkan_katalog()
        elif pilih == "0":
            break
        else:
            print("[!] Pilihan tidak valid.")


def menu_transaksi_kasir(katalog, antrean_dapur, riwayat_dll, nomor_struk_berikutnya):
    """Sub-menu transaksi kasir menggunakan Stack Undo (Modul 3A) & Checkout."""
    keranjang = PutriUndoStack()
    nama_pelanggan = input_teks_wajib("Masukkan nama pelanggan: ")

    while True:
        print(f"\n--- KASIR AKTIF | Pelanggan: {nama_pelanggan} (Struk #{nomor_struk_berikutnya}) ---")
        print("1. Lihat Katalog Menu")
        print("2. Tambah Item ke Pesanan (Push ke Stack & Kurangi Stok)")
        print("3. Undo Item Terakhir (Pop Stack & Kembalikan Stok)")
        print("4. Lihat Keranjang Pesanan")
        print("5. Checkout & Bayar (Kirim ke Antrean Dapur + Simpan Struk DLL)")
        print("0. Batalkan Pesanan & Kembali (Kembalikan Semua Stok)")
        pilih = input("Pilih aksi kasir: ").strip()

        if pilih == "1":
            katalog.putri_tampilkan_katalog()
        elif pilih == "2":
            katalog.putri_tampilkan_katalog()
            kode = input_int("Masukkan kode menu: ", 1)
            jumlah = input_int("Masukkan jumlah porsi: ", 1)
            berhasil, pesan = keranjang.putri_push_item(katalog, kode, jumlah)
            print(("[OK] " if berhasil else "[!] ") + pesan)
        elif pilih == "3":
            item_undo = keranjang.putri_pop_undo(katalog)
            if item_undo is None:
                print("[!] Keranjang kosong, tidak ada item untuk di-Undo.")
            else:
                print(
                    f"[OK] Undo berhasil: {item_undo.nama_menu} x{item_undo.jumlah} "
                    f"dibatalkan & stok dikembalikan."
                )
        elif pilih == "4":
            keranjang.putri_tampilkan_keranjang()
        elif pilih == "5":
            if keranjang.putri_is_empty():
                print("[!] Keranjang masih kosong. Tambahkan item terlebih dahulu.")
                continue
            total_harga = keranjang.putri_hitung_total_harga()
            total_porsi = keranjang.putri_hitung_total_porsi()
            keranjang.putri_tampilkan_keranjang()
            print(f"Total yang harus dibayar: {format_rupiah(total_harga)}")
            uang_bayar = input_int("Masukkan uang pembayaran (Rp): ", total_harga)
            kembalian = uang_bayar - total_harga

            items_head = keranjang.putri_ekspor_dan_kosongkan()
            pesanan = MusdalipaPesanan(
                nomor_struk_berikutnya,
                nama_pelanggan,
                items_head,
                total_porsi,
                total_harga,
            )
            antrean_dapur.musdalipa_enqueue(pesanan)
            riwayat_dll.musdalipa_tambah_struk(pesanan, uang_bayar, kembalian)
            print(
                f"[OK] Transaksi Struk #{nomor_struk_berikutnya} lunas! "
                f"Kembalian: {format_rupiah(kembalian)} | "
                f"Masuk antrean dapur: {pesanan.keterangan_antrean}."
            )
            riwayat_dll.musdalipa_tampilkan_struk_aktif()
            return nomor_struk_berikutnya + 1
        elif pilih == "0":
            jumlah_batal = 0
            while not keranjang.putri_is_empty():
                keranjang.putri_pop_undo(katalog)
                jumlah_batal += 1
            print(f"[OK] Pesanan dibatalkan ({jumlah_batal} baris item dikembalikan ke stok).")
            return nomor_struk_berikutnya
        else:
            print("[!] Pilihan tidak valid.")


def menu_antrean_dapur(antrean_dapur):
    """Sub-menu manajemen antrean dapur (Modul 2)."""
    while True:
        print("\n--- MANAJEMEN ANTREAN DAPUR (MODUL 2 - KELOMPOK 5) ---")
        print("1. Tampilkan Antrean Dapur")
        print("2. Lihat Pesanan Terdepan (Peek)")
        print("3. Proses & Sajikan Pesanan Terdepan (Dequeue)")
        print("0. Kembali ke Menu Utama")
        pilih = input("Pilih aksi: ").strip()

        if pilih == "1":
            antrean_dapur.musdalipa_tampilkan_antrean()
        elif pilih == "2":
            depan = antrean_dapur.musdalipa_peek()
            if depan is None:
                print("[!] Antrean dapur kosong.")
            else:
                print(
                    f"[PEEK] Struk #{depan.nomor_struk} | Pelanggan: {depan.nama_pelanggan} | "
                    f"{depan.total_porsi} porsi | {format_rupiah(depan.total_harga)} | "
                    f"[{depan.keterangan_antrean}]"
                )
        elif pilih == "3":
            selesai = antrean_dapur.musdalipa_dequeue()
            if selesai is None:
                print("[!] Antrean dapur kosong, tidak ada pesanan yang diproses.")
            else:
                print(
                    f"[OK] Pesanan Struk #{selesai.nomor_struk} ({selesai.nama_pelanggan}) "
                    f"telah selesai disajikan!"
                )
        elif pilih == "0":
            break
        else:
            print("[!] Pilihan tidak valid.")


def menu_riwayat_struk(riwayat_dll):
    """Sub-menu navigasi riwayat struk Doubly Linked List (Modul 3B)."""
    while True:
        print("\n--- NAVIGASI RIWAYAT STRUK DLL (MODUL 3B) ---")
        print("1. Tampilkan Struk Aktif (Current)")
        print("2. Navigasi Mundur (Prev)")
        print("3. Navigasi Maju (Next)")
        print("4. Lompat ke Struk Pertama (Head)")
        print("5. Lompat ke Struk Terakhir (Tail)")
        print("6. Tampilkan Daftar Ringkas Semua Struk")
        print("0. Kembali ke Menu Utama")
        pilih = input("Pilih aksi: ").strip()

        if pilih == "1":
            riwayat_dll.musdalipa_tampilkan_struk_aktif()
        elif pilih == "2":
            ok, msg = riwayat_dll.musdalipa_mundur()
            print(("[OK] " if ok else "[!] ") + msg)
            if ok:
                riwayat_dll.musdalipa_tampilkan_struk_aktif()
        elif pilih == "3":
            ok, msg = riwayat_dll.musdalipa_maju()
            print(("[OK] " if ok else "[!] ") + msg)
            if ok:
                riwayat_dll.musdalipa_tampilkan_struk_aktif()
        elif pilih == "4":
            if riwayat_dll.musdalipa_ke_awal():
                riwayat_dll.musdalipa_tampilkan_struk_aktif()
            else:
                print("[!] Belum ada riwayat struk.")
        elif pilih == "5":
            if riwayat_dll.musdalipa_ke_akhir():
                riwayat_dll.musdalipa_tampilkan_struk_aktif()
            else:
                print("[!] Belum ada riwayat struk.")
        elif pilih == "6":
            riwayat_dll.musdalipa_tampilkan_ringkasan()
        elif pilih == "0":
            break
        else:
            print("[!] Pilihan tidak valid.")


def jalankan_program():
    """Titik masuk utama aplikasi CLI Kasir Warkop Walikota Kelompok 5."""
    katalog = PutriMenuLinkedList()
    antrean_dapur = MusdalipaAntreanDapur()
    riwayat_dll = MusdalipaRiwayatStrukDLL()
    analitik = AisyahAnalitikLaporan()
    nomor_struk = 1001

    while True:
        print("\n" + "=" * 62)
        print("   SISTEM KASIR & ANTREAN DAPUR WARKOP WALIKOTA (KELOMPOK 5)")
        print("=" * 62)
        print("1. Lihat Katalog Menu")
        print("2. Kelola Katalog Menu (Tambah / Cari / Reverse List)")
        print("3. Transaksi Kasir & Buat Pesanan Baru (Stack Undo -> Queue)")
        print("4. Manajemen Antrean Dapur (Pesanan ke-3 Prioritas Depan)")
        print("5. Navigasi Riwayat Struk (Doubly Linked List Maju/Mundur)")
        print("6. Urutkan Daftar Menu (Quick Sort: Kode Menu Asc)")
        print("7. TUTUP KASIR & Simpan Laporan (laporan_warkop_walikota.txt)")
        print("0. Keluar Program")
        print("=" * 62)
        pilihan = input("Pilih menu utama: ").strip()

        if pilihan == "1":
            katalog.putri_tampilkan_katalog()
        elif pilihan == "2":
            menu_kelola_katalog(katalog)
        elif pilihan == "3":
            nomor_struk = menu_transaksi_kasir(
                katalog, antrean_dapur, riwayat_dll, nomor_struk
            )
        elif pilihan == "4":
            menu_antrean_dapur(antrean_dapur)
        elif pilihan == "5":
            menu_riwayat_struk(riwayat_dll)
        elif pilihan == "6":
            analitik.aisyah_urutkan_menu(katalog)
        elif pilihan == "7":
            analitik.aisyah_tutup_kasir(riwayat_dll, katalog)
        elif pilihan == "0":
            print("Terima kasih telah menggunakan sistem kasir Warkop Walikota!")
            break
        else:
            print("[!] Pilihan menu tidak valid.")


if __name__ == "__main__":
    jalankan_program()
