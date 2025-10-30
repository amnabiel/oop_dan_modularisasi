class Penilaian:
    """
    Kelas untuk mengelola komponen penilaian mahasiswa.

    Atribut:
        _quiz (float): Nilai quiz (0–100)
        _tugas (float): Nilai tugas (0–100)
        _uts (float): Nilai UTS (0–100)
        _uas (float): Nilai UAS (0–100)
    """

    def __init__(self):
        self._quiz = 0.0
        self._tugas = 0.0
        self._uts = 0.0
        self._uas = 0.0

    # ---------------------------
    # Properti (getter & setter)
    # ---------------------------

    @property
    def quiz(self):
        return self._quiz

    @quiz.setter
    def quiz(self, nilai):
        if not 0 <= nilai <= 100:
            raise ValueError("❌ Nilai quiz harus antara 0–100!")
        self._quiz = float(nilai)

    @property
    def tugas(self):
        return self._tugas

    @tugas.setter
    def tugas(self, nilai):
        if not 0 <= nilai <= 100:
            raise ValueError("❌ Nilai tugas harus antara 0–100!")
        self._tugas = float(nilai)

    @property
    def uts(self):
        return self._uts

    @uts.setter
    def uts(self, nilai):
        if not 0 <= nilai <= 100:
            raise ValueError("❌ Nilai UTS harus antara 0–100!")
        self._uts = float(nilai)

    @property
    def uas(self):
        return self._uas

    @uas.setter
    def uas(self, nilai):
        if not 0 <= nilai <= 100:
            raise ValueError("❌ Nilai UAS harus antara 0–100!")
        self._uas = float(nilai)

    # ---------------------------
    # Metode utama
    # ---------------------------

    def set_nilai(self, quiz, tugas, uts, uas):
        """Mengatur semua nilai sekaligus."""
        self.quiz = quiz
        self.tugas = tugas
        self.uts = uts
        self.uas = uas

    def hitung_nilai_akhir(self):
        """Hitung nilai akhir berdasarkan bobot."""
        return round(
            (self._quiz * 0.10)
            + (self._tugas * 0.20)
            + (self._uts * 0.30)
            + (self._uas * 0.40),
            2
        )

    def get_predikat(self):
        """Tentukan predikat huruf berdasarkan nilai akhir."""
        nilai = self.hitung_nilai_akhir()
        if nilai >= 85:
            return "A"
        elif nilai >= 75:
            return "B"
        elif nilai >= 65:
            return "C"
        elif nilai >= 50:
            return "D"
        else:
            return "E"
