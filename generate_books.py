#!/usr/bin/env python3
import argparse
import os
import random
import sys
import time
from datetime import datetime

import mysql.connector
from mysql.connector import Error

INSERT_SQL = (
    "INSERT INTO buku "
    "(id_kategori, isbn, judul, penulis, penerbit, tahun_terbit, stok, active) "
    "VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
)

NAMA_DEPAN = [
    "Ahmad", "Budi", "Citra", "Dewi", "Eko", "Fajar", "Gita", "Hadi", "Indah",
    "Joko", "Kartika", "Lestari", "Mahendra", "Nadia", "Oka", "Putri", "Rahmat",
    "Sari", "Teguh", "Utami", "Vina", "Wahyu", "Yusuf", "Zahra", "Anton",
    "Bayu", "Dian", "Farida", "Galih", "Hendra", "Intan", "Kusuma", "Maya",
]
NAMA_BELAKANG = [
    "Pratama", "Santoso", "Wijaya", "Hidayat", "Saputra", "Nugroho", "Rahayu",
    "Kusumo", "Permana", "Setiawan", "Lubis", "Siregar", "Harahap", "Nasution",
    "Hakim", "Wibowo", "Susanto", "Purnomo", "Gunawan", "Halim", "Maulana",
]
PENERBIT = [
    "Penerbit Nusantara Pustaka", "Gramedia Dummy Press", "Kwitang Media",
    "Pustaka Cakrawala", "Balai Pustaka Dummy", "Penerbit Bumi Aksara Dummy",
    "Mizan Dummy Utama", "Kepustakaan Populer Dummy", "Pustaka Jaya Dummy",
    "Penerbit Garuda Ilmu", "Intisari Dummy", "Pustaka Pelajar Dummy",
]

KATA_SEJARAH_ID = [
    "Senja", "Fajar", "Api", "Tanah", "Samudra", "Perjuangan", "Nusantara",
    "Kerajaan", "Pahlawan", "Bumi", "Revolusi", "Jejak", "Merdeka", "Rempah",
    "Candi", "Laskar", "Bara", "Batavia", "Majapahit", "Sriwijaya",
]
KATA_SEJARAH_DUNIA = [
    "Kekaisaran", "Perang", "Mahkota", "Benteng", "Samurai", "Legiun", "Revolusi",
    "Istana", "Peradaban", "Pelayaran", "Takhta", "Badai", "Kesatria", "Fajar",
    "Reruntuhan", "Pengasingan", "Sutra", "Renaisans",
]
KATA_PSIKOLOGI = [
    "Pikiran", "Kepribadian", "Emosi", "Perilaku", "Memori", "Kecemasan",
    "Motivasi", "Kesadaran", "Kebiasaan", "Persepsi", "Trauma", "Empati",
    "Identitas", "Keputusan", "Relasi", "Stres", "Potensi", "Pertumbuhan",
]
KATA_BIOGRAFI = [
    "Kisah", "Catatan", "Perjalanan", "Kenangan", "Warisan", "Surat", "Jejak",
    "Langkah", "Memoar", "Lembar", "Pengabdian", "Hikayat",
]

KATA_PRG_DASAR = [
    "Python", "Java", "C++", "Algoritma", "Struktur Data", "Logika Pemrograman",
    "Pemrograman Berorientasi Objek", "Rekursi", "Pemrograman Fungsional", "Kotlin",
    "Go", "Rust", "Pseudocode", "Debugging", "Clean Code",
]
KATA_PRG_WEB = [
    "JavaScript", "PHP", "Laravel", "React", "Flutter", "Android", "HTML dan CSS",
    "Node.js", "REST API", "Vue", "TypeScript", "Next.js", "Aplikasi Web",
    "Aplikasi Mobile", "Tailwind CSS",
]
KATA_DATA_AI = [
    "MySQL", "PostgreSQL", "SQL", "NoSQL", "Machine Learning", "Deep Learning",
    "Data Science", "MongoDB", "Big Data", "Normalisasi Data", "Kecerdasan Buatan",
    "Analisis Data", "Data Warehouse", "Neural Network",
]
KATA_JARINGAN = [
    "Jaringan Komputer", "Keamanan Siber", "Kriptografi", "Linux", "Firewall",
    "TCP/IP", "Cloud Computing", "Docker", "Administrasi Server", "Etika Hacking",
    "Forensik Digital", "Keamanan Web", "Router dan Switch", "DevOps",
]
KATA_EKONOMI = [
    "Bisnis", "Investasi", "Manajemen", "Keuangan", "Startup", "Pemasaran",
    "Akuntansi", "Kewirausahaan", "Ekonomi Digital", "UMKM", "Pasar Modal",
    "Strategi", "Kepemimpinan", "Perdagangan",
]
KATA_SAINS = [
    "Alam Semesta", "Fisika", "Biologi", "Kimia", "Astronomi", "Matematika",
    "Evolusi", "Energi", "Bumi", "Teknologi", "Antariksa", "Lautan", "Genetika", "Iklim",
]

KATA_POLITIK = [
    "Demokrasi", "Kekuasaan", "Pemilu", "Partai Politik", "Pemerintahan",
    "Kebijakan Publik", "Otonomi Daerah", "Reformasi", "Parlemen", "Diplomasi",
    "Negara", "Oposisi", "Birokrasi", "Kedaulatan",
]
KATA_PERLAWANAN = [
    "Perlawanan", "Gerakan Rakyat", "Aktivisme", "Aksi Massa", "Gerakan Mahasiswa",
    "Kebebasan", "Pembangkangan Sipil", "Solidaritas", "Perjuangan Buruh",
    "Gerakan Sosial", "Protes", "Suara Rakyat", "Kemerdekaan", "Perubahan",
]
KATA_IDEOLOGI = [
    "Ideologi", "Liberalisme", "Sosialisme", "Nasionalisme", "Pancasila",
    "Pemikiran Politik", "Filsafat Politik", "Konstitusi", "Keadilan", "Republik",
    "Kebebasan", "Kesetaraan", "Kekuasaan", "Hegemoni",
]
KATA_HUKUM_HAM = [
    "Hak Asasi Manusia", "Hukum Tata Negara", "Konstitusi", "Demokrasi", "Keadilan",
    "Kebebasan Berpendapat", "Supremasi Hukum", "Hak Sipil", "Anti-Korupsi",
    "Peradilan", "Kebebasan Pers", "Reformasi Hukum",
]

TEMPLATE_JUDUL = {
    "SEJ-01": ("{a} {b} di Tanah Jawa", "{a} dan {b}", "Kisah {a} di Bumi {b}", "{a} Pulau {b}"),
    "SEJ-02": ("{a} {b} Dunia", "Di Balik {a} {b}", "{a} yang Hilang: {b}", "Gema {a} dan {b}"),
    "PSI-01": ("Memahami {a} dan {b}", "{a} Klinis: {b}", "Panduan {a} & {b}", "Mengenal {a} Lewat {b}"),
    "PSI-02": ("{a} dalam {b} Sosial", "Psikologi {a} dan {b}", "{a} & {b} pada Remaja", "Dinamika {a} dan {b}"),
    "PSI-03": ("Ilmu {a} dan {b}", "{a} Kognitif: {b}", "Mengelola {a} dan {b}", "Sains {a} & {b}"),
    "SEJ-03": ("{a} Sang Pelopor: {b}", "{a} Seorang Tokoh {b}", "Memoar {a} dan {b}", "Dari {a} ke {b}"),
    "PRG-01": ("Belajar {a} dari Nol", "Panduan Praktis {a} untuk Pemula", "{a} dan {b}: Konsep Dasar", "Dasar-Dasar {a} dengan Studi Kasus"),
    "PRG-02": ("Membangun Aplikasi dengan {a}", "{a} dan {b} Praktis", "Pemrograman {a} untuk Pemula", "Mahir {a} dengan {b}"),
    "PRG-03": ("Pengantar {a}", "{a} dan {b} untuk Pemula", "Menguasai {a}", "Praktik {a} dengan {b}"),
    "TEK-01": ("Dasar-Dasar {a}", "{a} dan {b} Terapan", "Panduan {a} untuk Profesional", "Memahami {a} dan {b}"),
    "EKO-01": ("Rahasia {a} Modern", "{a} dan {b} bagi Pemula", "Strategi {a} di Era Digital", "Dasar-Dasar {a}"),
    "SAS-01": ("Mengenal {a}", "Rahasia {a} dan {b}", "{a} untuk Semua Orang", "Petualangan {a} dan {b}"),
    "POL-01": ("Pengantar {a}", "{a} dan {b} di Indonesia", "Memahami {a} dan {b}", "Dinamika {a} dan {b}"),
    "POL-02": ("Sejarah {a} di Nusantara", "{a} dan {b}: Catatan Gerakan", "Suara dari {a}", "Jalan {a} dan {b}"),
    "POL-03": ("Pengantar {a}", "{a} dan {b}: Sebuah Kajian", "Memikirkan {a}", "Antara {a} dan {b}"),
    "HUK-01": ("Memahami {a} dan {b}", "Dasar-Dasar {a}", "Perjuangan {a} dan {b}", "Kajian {a} dan {b}"),
}
KATA_PER_KATEGORI = {
    "SEJ-01": (KATA_SEJARAH_ID, KATA_SEJARAH_ID),
    "SEJ-02": (KATA_SEJARAH_DUNIA, KATA_SEJARAH_DUNIA),
    "PSI-01": (KATA_PSIKOLOGI, KATA_PSIKOLOGI),
    "PSI-02": (KATA_PSIKOLOGI, KATA_PSIKOLOGI),
    "PSI-03": (KATA_PSIKOLOGI, KATA_PSIKOLOGI),
    "SEJ-03": (KATA_BIOGRAFI, KATA_SEJARAH_ID),
    "PRG-01": (KATA_PRG_DASAR, KATA_PRG_DASAR),
    "PRG-02": (KATA_PRG_WEB, KATA_PRG_WEB),
    "PRG-03": (KATA_DATA_AI, KATA_DATA_AI),
    "TEK-01": (KATA_JARINGAN, KATA_JARINGAN),
    "EKO-01": (KATA_EKONOMI, KATA_EKONOMI),
    "SAS-01": (KATA_SAINS, KATA_SAINS),
    "POL-01": (KATA_POLITIK, KATA_POLITIK),
    "POL-02": (KATA_PERLAWANAN, KATA_PERLAWANAN),
    "POL-03": (KATA_IDEOLOGI, KATA_IDEOLOGI),
    "HUK-01": (KATA_HUKUM_HAM, KATA_HUKUM_HAM),
}


def kunci_kategori(kode):
    return kode.replace("KAT-", "", 1)


def buat_judul(rng, kode):
    kunci = kunci_kategori(kode)
    kata_a, kata_b = KATA_PER_KATEGORI.get(kunci, (KATA_PSIKOLOGI, KATA_SEJARAH_ID))
    templates = TEMPLATE_JUDUL.get(kunci, ("{a} dan {b}",))
    a = rng.choice(kata_a)
    b = rng.choice(kata_b)
    while b == a:
        b = rng.choice(kata_b)
    judul = rng.choice(templates).format(a=a, b=b)
    return judul[:200]


def buat_isbn13(rng, terpakai):
    while True:
        badan = "978" + "".join(str(rng.randint(0, 9)) for _ in range(9))
        total = sum(int(d) * (1 if i % 2 == 0 else 3) for i, d in enumerate(badan))
        cek = (10 - total % 10) % 10
        isbn = badan + str(cek)
        if isbn not in terpakai:
            terpakai.add(isbn)
            return isbn


def buat_penulis(rng):
    return f"{rng.choice(NAMA_DEPAN)} {rng.choice(NAMA_BELAKANG)}"[:120]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Menambahkan data buku dummy ke tabel buku (data lama tidak dihapus)."
    )
    parser.add_argument("--count", type=int, default=500000,
                        help="Jumlah baris BARU yang ditambahkan (default 500000)")
    parser.add_argument("--batch-size", type=int, default=2000,
                        help="Jumlah baris per batch insert (default 2000)")
    parser.add_argument("--seed", type=int, default=None,
                        help="Seed random agar hasil bisa diulang (opsional)")
    args = parser.parse_args()
    if args.count < 1 or args.batch_size < 1:
        parser.error("--count dan --batch-size harus lebih dari 0")
    return args


def koneksi():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "db_perpustakaan_kwitang"),
        charset="utf8mb4",
        autocommit=False,
    )


def main():
    args = parse_args()
    rng = random.Random(args.seed)
    tahun_sekarang = datetime.now().year

    try:
        conn = koneksi()
    except Error as e:
        print(f"Gagal terhubung ke MySQL: {e}")
        print("Pastikan MySQL di Laragon sudah Start dan DB_* sudah benar.")
        sys.exit(1)

    cursor = conn.cursor()
    total_masuk = 0

    try:
        cursor.execute("SELECT id, kode_kategori FROM kategori")
        kategori = cursor.fetchall()
        if not kategori:
            print("Tabel kategori masih kosong. Jalankan sql/insert_categories.sql dulu.")
            sys.exit(1)
        print(f"Ditemukan {len(kategori)} kategori.")

        print("Membaca ISBN yang sudah ada...")
        cursor.execute("SELECT isbn FROM buku")
        isbn_terpakai = {row[0] for row in cursor}
        print(f"ISBN existing: {len(isbn_terpakai)}")

        print(f"Menambahkan {args.count} buku (batch {args.batch_size})...")
        mulai = time.time()

        while total_masuk < args.count:
            ukuran = min(args.batch_size, args.count - total_masuk)
            batch = []
            for _ in range(ukuran):
                id_kat, kode = rng.choice(kategori)
                batch.append((
                    id_kat,
                    buat_isbn13(rng, isbn_terpakai),
                    buat_judul(rng, kode),
                    buat_penulis(rng),
                    rng.choice(PENERBIT),
                    rng.randint(1980, tahun_sekarang),
                    rng.randint(1, 30),
                    1,
                ))
            cursor.executemany(INSERT_SQL, batch)
            conn.commit()
            total_masuk += ukuran

            persen = total_masuk / args.count * 100
            lewat = time.time() - mulai
            print(f"\rProgress: {total_masuk}/{args.count} ({persen:5.1f}%) - {lewat:6.1f} detik",
                  end="", flush=True)

        print(f"\nSelesai. {total_masuk} buku baru ditambahkan dalam {time.time() - mulai:.1f} detik.")

    except KeyboardInterrupt:
        conn.rollback()
        print(f"\nDihentikan. {total_masuk} baris sebelum batch terakhir sudah tersimpan.")
    except Error as e:
        conn.rollback()
        print(f"\nError MySQL: {e}")
        print(f"{total_masuk} baris sebelum batch yang gagal sudah tersimpan.")
        sys.exit(1)
    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    main()