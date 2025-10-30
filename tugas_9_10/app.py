import csv
import os
from tracker.mahasiswa import Mahasiswa
from tracker.rekap_kelas import RekapKelas
from tracker.report import build_markdown_report, save_text

# Fungsi membaca file CSV
def load_mahasiswa_csv(path):
    """Baca file mahasiswa (nim, nama)."""
    data = []
    with open(path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append((row["nim"], row["nama"]))
    return data

def load_grades_csv(path):
    """Baca file nilai (quiz, tugas, uts, uas)."""
    data = {}
    with open(path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            data[row["student_id"]] = {
                "quiz": float(row["quiz"]),
                "tugas": float(row["tugas"]),
                "uts": float(row["uts"]),
                "uas": float(row["uas"])
            }
    return data

def load_attendance_csv(path):
    data = {}
    with open(path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Jika kolom 'hadir_persen' ada, pakai langsung
            if "hadir_persen" in row:
                try:
                    data[row["student_id"]] = float(row["hadir_persen"])
                except ValueError:
                    data[row["student_id"]] = 0.0
            else:
                # Jika tidak ada, hitung rata-rata dari kolom 0/1 mingguan
                hadir = []
                for w in row:
                    if w != "student_id" and row[w].strip() != "":
                        try:
                            hadir.append(int(row[w]))
                        except ValueError:
                            pass
                if len(hadir) > 0:
                    rata2 = sum(hadir) / len(hadir) * 100
                    data[row["student_id"]] = round(rata2, 2)
                else:
                    data[row["student_id"]] = 0.0
    return data

# Fungsi utama untuk memproses laporan

def muat_data(r, csv_mahasiswa, csv_nilai, csv_hadir):
    """Muat semua data mahasiswa, nilai, dan kehadiran ke dalam RekapKelas."""
    daftar = load_mahasiswa_csv(csv_mahasiswa)
    nilai = load_grades_csv(csv_nilai)
    hadir = load_attendance_csv(csv_hadir)

    for nim, nama in daftar:
        m = Mahasiswa(nim, nama)
        r.tambah_mahasiswa(m)
        r.set_hadir(nim, hadir.get(nim, 0))

        if nim in nilai:
            g = nilai[nim]
            r.set_penilaian(nim, g["quiz"], g["tugas"], g["uts"], g["uas"])
        else:
            print(f"⚠️ Tidak ada nilai untuk NIM {nim}")

    print("✅ Data berhasil dimuat dari CSV!")


# Fungsi menyimpan kembali ke CSV
def simpan_data_csv(r, csv_mahasiswa, csv_nilai, csv_hadir):
    """Menyimpan data mahasiswa, nilai, dan kehadiran ke file CSV."""
    import csv

    # 1️⃣ Simpan daftar mahasiswa
    with open(csv_mahasiswa, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["nim", "nama"])
        for nim, m in r.mahasiswa.items():
            writer.writerow([nim, m.nama])

    # 2️⃣ Simpan nilai
    with open(csv_nilai, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["student_id", "quiz", "tugas", "uts", "uas"])
        for nim, m in r.mahasiswa.items():
            p = m.penilaian
            writer.writerow([nim, p.quiz, p.tugas, p.uts, p.uas])

    # 3️⃣ Simpan kehadiran
    with open(csv_hadir, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["student_id", "hadir_persen"])
        for nim, m in r.mahasiswa.items():
            writer.writerow([nim, m.hadir])

    print("✅ Semua data berhasil disimpan ke folder 'data/'")

# Fungsi menampilkan mahasiswa dengan nilai < 70

def tampilkan_nilai_rendah(r):
    """Menampilkan daftar mahasiswa dengan nilai akhir di bawah 70."""
    hasil = r.rekap()
    rendah = [d for d in hasil if d["nilai_akhir"] < 70]

    if not rendah:
        print("✅ Tidak ada mahasiswa dengan nilai di bawah 70.")
        return

    print("\n=== Daftar Mahasiswa dengan Nilai < 70 ===")
    print(f"{'NIM':<12} {'Nama':<20} {'Nilai Akhir':<12} {'Predikat'}")
    print("-" * 55)
    for d in rendah:
        print(f"{d['nim']:<12} {d['nama']:<20} {d['nilai_akhir']:<12} {d['predikat']}")
    print("-" * 55)
    print(f"Total: {len(rendah)} mahasiswa dengan nilai < 70")


# Menu CLI interaktif
def menu_cli():
    base_dir = os.path.dirname(__file__)
    csv_mahasiswa = os.path.join(base_dir, "data", "mahasiswa_TI23A5.csv")
    csv_nilai = os.path.join(base_dir, "data", "grades.csv")
    csv_hadir = os.path.join(base_dir, "data", "attendance.csv")
    out_dir = os.path.join(base_dir, "out")
    os.makedirs(out_dir, exist_ok=True)

    r = RekapKelas()
    data_loaded = False

    while True:
        print("\n=== Student Performance Tracker ===")
        print("1) Muat data dari CSV")
        print("2) Tambah mahasiswa")
        print("3) Ubah presensi")
        print("4) Ubah nilai")
        print("5) Lihat rekap")
        print("6) Tampilkan mahasiswa dengan nilai < 70")
        print("7) Simpan laporan Markdown")
        print("8) Keluar")
        print("9) Simpan data ke CSV") 

        pilihan = input("Pilih menu [1-7]: ").strip()

        if pilihan == "1":
            if not (os.path.exists(csv_mahasiswa) and os.path.exists(csv_nilai) and os.path.exists(csv_hadir)):
                print("❌ Pastikan semua file CSV ada di folder 'data/'.")
                continue
            muat_data(r, csv_mahasiswa, csv_nilai, csv_hadir)
            data_loaded = True

        elif pilihan == "2":
            nim = input("Masukkan NIM: ").strip()
            nama = input("Masukkan Nama: ").strip()
            m = Mahasiswa(nim, nama)
            r.tambah_mahasiswa(m)
            print(f"✅ Mahasiswa {nama} berhasil ditambahkan.")

        elif pilihan == "3":
            nim = input("Masukkan NIM: ").strip()
            if not r.cari_mahasiswa(nim):
                print("⚠️ NIM tidak ditemukan.")
                continue
            persen = float(input("Masukkan persentase kehadiran (0–100): "))
            r.set_hadir(nim, persen)
            print("✅ Kehadiran berhasil diperbarui.")

        elif pilihan == "4":
            nim = input("Masukkan NIM: ").strip()
            if not r.cari_mahasiswa(nim):
                print("⚠️ NIM tidak ditemukan.")
                continue
            quiz = float(input("Nilai Quiz: "))
            tugas = float(input("Nilai Tugas: "))
            uts = float(input("Nilai UTS: "))
            uas = float(input("Nilai UAS: "))
            r.set_penilaian(nim, quiz, tugas, uts, uas)
            print("✅ Nilai berhasil diperbarui.")

        elif pilihan == "5":
            if not data_loaded and not r.mahasiswa:
                print("⚠️ Data belum dimuat. Pilih menu 1 dulu.")
                continue
            hasil = r.rekap()
            print("\n=== Rekap Nilai Mahasiswa ===")
            print(f"{'NIM':<12} {'Nama':<20} {'Hadir(%)':<10} {'Nilai Akhir':<13} {'Predikat'}")
            print("-" * 65)
            for d in hasil:
                print(f"{d['nim']:<12} {d['nama']:<20} {d['hadir']:<10} {d['nilai_akhir']:<13} {d['predikat']}")
            print("-" * 65)

        elif pilihan == "6":
            if not r.mahasiswa:
                print("⚠️ Data belum dimuat, pilih menu 1 dulu.")
                continue
            tampilkan_nilai_rendah(r)


        elif pilihan == "7":
            if not data_loaded and not r.mahasiswa:
                print("⚠️ Data belum dimuat. Pilih menu 1 dulu.")
                continue
            hasil = r.rekap()
            md = build_markdown_report(hasil)
            out_path = os.path.join(out_dir, "laporan_TI23A5.md")
            save_text(out_path, md)
            print(f"✅ Laporan berhasil disimpan ke: {out_path}")

        elif pilihan == "8":
            print("👋 Terima kasih, program selesai.")
            break

        elif pilihan == "9":
            if not r.mahasiswa:
                print("⚠️ Belum ada data untuk disimpan.")
                continue
            simpan_data_csv(r, csv_mahasiswa, csv_nilai, csv_hadir)


        else:
            print("⚠️ Pilihan tidak valid, coba lagi.")
        
if __name__ == "__main__":
    menu_cli()
