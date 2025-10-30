from tracker.penilaian import Penilaian
class Mahasiswa:
    """
    Representasi data seorang mahasiswa.
    
    Atribut:
        _nim (str): Nomor Induk Mahasiswa
        _nama (str): Nama mahasiswa
        _hadir (float): Persentase kehadiran (0–100)
        _penilaian (Penilaian): Objek nilai mahasiswa
    """

    def __init__(self, nim, nama):
        # Enkapsulasi dengan atribut protected (underscore)
        self._nim = nim
        self._nama = nama
        self._hadir = 0.0
        self._penilaian = Penilaian()  # objek penilaian kosong saat dibuat

    # ---------------------------
    # Properti (getter & setter)
    # ---------------------------

    @property
    def nim(self):
        """Mengembalikan NIM mahasiswa."""
        return self._nim

    @property
    def nama(self):
        """Mengembalikan nama mahasiswa."""
        return self._nama

    @property
    def hadir(self):
        """Mengembalikan persentase kehadiran mahasiswa."""
        return self._hadir

    @hadir.setter
    def hadir(self, nilai):
        """Mengatur persentase kehadiran (0–100)."""
        if not 0 <= nilai <= 100:
            raise ValueError("❌ Persentase kehadiran harus 0–100!")
        self._hadir = round(nilai, 2)

    @property
    def penilaian(self):
        """Mengembalikan objek Penilaian mahasiswa."""
        return self._penilaian

    # ---------------------------
    # Metode tambahan
    # ---------------------------

    def set_hadir(self, persen):
        """Set kehadiran mahasiswa."""
        self.hadir = persen  # otomatis lewat property di atas

    def set_penilaian(self, quiz, tugas, uts, uas):
        """Set nilai komponen mahasiswa."""
        self._penilaian.set_nilai(quiz, tugas, uts, uas)

    def hitung_nilai_akhir(self):
        """Hitung nilai akhir dari objek penilaian."""
        return self._penilaian.hitung_nilai_akhir()

    def get_predikat(self):
        """Mengembalikan predikat berdasarkan nilai akhir."""
        return self._penilaian.get_predikat()
