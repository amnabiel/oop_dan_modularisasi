from tracker.mahasiswa import Mahasiswa
class RekapKelas:
    """Kelas untuk mengelola daftar mahasiswa dalam satu kelas."""

    def __init__(self):
        self.mahasiswa = {}

    def tambah_mahasiswa(self, mhs: Mahasiswa):
        """Menambahkan objek Mahasiswa ke daftar."""
        self.mahasiswa[mhs.nim] = mhs

    def cari_mahasiswa(self, nim):
        """Mengembalikan objek Mahasiswa berdasarkan NIM."""
        return self.mahasiswa.get(nim)

    def set_hadir(self, nim, persen):
        """Mengatur kehadiran mahasiswa tertentu."""
        mhs = self.cari_mahasiswa(nim)
        if mhs:
            mhs.set_hadir(persen)

    def set_penilaian(self, nim, quiz, tugas, uts, uas):
        """Mengatur nilai mahasiswa tertentu."""
        mhs = self.cari_mahasiswa(nim)
        if mhs:
            mhs.set_penilaian(quiz, tugas, uts, uas)

    def rekap(self):
        """Menghasilkan daftar rekap nilai semua mahasiswa."""
        hasil = []
        for nim, mhs in self.mahasiswa.items():
            nilai_akhir = mhs.hitung_nilai_akhir()
            predikat = mhs.get_predikat()
            hasil.append({
                "nim": nim,
                "nama": mhs.nama,
                "hadir": mhs.hadir,
                "nilai_akhir": nilai_akhir,
                "predikat": predikat
            })
        return hasil
