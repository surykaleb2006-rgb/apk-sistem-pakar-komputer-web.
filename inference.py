from knowledge_base import KERUSAKAN, ATURAN


def hitung_cf(nilai_cf):
    if not nilai_cf:
        return 0

    hasil = nilai_cf[0]

    for cf in nilai_cf[1:]:
        hasil = hasil + (cf * (1 - hasil))

    return hasil


def diagnosis(gejala_dipilih):

    aturan_aktif = []
    hasil_cf = {}

    # Mengubah pilihan gejala menjadi set
    gejala_dipilih = set(gejala_dipilih)

    # Proses Forward Chaining
    for aturan in ATURAN:

        gejala_aturan = set(aturan["gejala"])

        # Memeriksa apakah semua gejala aturan dipilih
        if gejala_aturan.issubset(gejala_dipilih):

            aturan_aktif.append(aturan)

            kode = aturan["kerusakan"]

            if kode not in hasil_cf:
                hasil_cf[kode] = []

            hasil_cf[kode].append(aturan["cf"])

    # Jika tidak ada aturan cocok
    if not hasil_cf:
        return None, aturan_aktif

    # Perhitungan Certainty Factor
    hasil_perhitungan = {}

    for kode, daftar_cf in hasil_cf.items():

        hasil_perhitungan[kode] = hitung_cf(daftar_cf)

    # Mengambil nilai CF tertinggi
    kode_terbaik = max(
        hasil_perhitungan,
        key=hasil_perhitungan.get
    )

    data = KERUSAKAN[kode_terbaik]

    hasil = {
        "kode": kode_terbaik,
        "nama": data["nama"],
        "penyebab": data["penyebab"],
        "solusi": data["solusi"],
        "cf": hasil_perhitungan[kode_terbaik] * 100
    }

    return hasil, aturan_aktif