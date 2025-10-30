import os
def build_markdown_report(data):
    """Membangun isi laporan dalam format Markdown."""
    lines = []
    lines.append("# 📊 Laporan Nilai Kelas TI23A5\n")
    lines.append("| NIM | Nama | Kehadiran (%) | Nilai Akhir | Predikat |")
    lines.append("|-----|------|---------------|--------------|-----------|")

    total_nilai = 0
    total_hadir = 0

    for d in data:
        lines.append(
            f"| {d['nim']} | {d['nama']} | {d['hadir']} | {d['nilai_akhir']} | {d['predikat']} |"
        )
        total_nilai += d["nilai_akhir"]
        total_hadir += d["hadir"]

    if len(data) > 0:
        rata_nilai = round(total_nilai / len(data), 2)
        rata_hadir = round(total_hadir / len(data), 2)
    else:
        rata_nilai = rata_hadir = 0

    lines.append("\n---")
    lines.append(f"**Rata-rata Nilai Akhir:** {rata_nilai}")
    lines.append(f"**Rata-rata Kehadiran:** {rata_hadir}%")

    return "\n".join(lines)


def save_text(path, text):
    """Menyimpan teks laporan ke file."""
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
