GEJALA = {
    "G01": "Komputer tidak bisa dinyalakan",
    "G02": "Komputer mati secara tiba-tiba",
    "G03": "Komputer sering mengalami restart",
    "G04": "Layar komputer berwarna biru",
    "G05": "Komputer terasa sangat lambat",
    "G06": "Komputer mengalami panas berlebihan",
    "G07": "Kipas komputer tidak berputar",
    "G08": "Tidak ada tampilan pada monitor",
    "G09": "Komputer mengeluarkan bunyi beep",
    "G10": "Komputer tidak dapat terhubung ke internet",
    "G11": "Hard disk tidak terdeteksi",
    "G12": "Aplikasi sering mengalami not responding",
    "G13": "Monitor berkedip atau bergaris",
    "G14": "Tampilan grafis pecah atau muncul artefak",
    "G15": "Komputer gagal masuk ke sistem operasi",
    "G16": "Sering muncul pesan error sistem",
    "G17": "Perangkat keras tidak terdeteksi motherboard",
    "G18": "Port USB pada komputer tidak berfungsi",
    "G19": "Penggunaan prosesor sangat tinggi",
    "G20": "Kipas komputer mengeluarkan suara berisik",
    "G21": "Jaringan Wi-Fi tidak terdeteksi",
    "G22": "Koneksi kabel LAN tidak berfungsi",
    "G23": "Aplikasi sering tertutup sendiri",
    "G24": "Penggunaan memori komputer sangat tinggi"
}

KERUSAKAN = {
    "K01": {
        "nama": "Kerusakan Power Supply",
        "penyebab": "Gangguan sumber daya listrik, kabel daya rusak, atau power supply tidak mampu menyuplai listrik secara stabil.",
        "solusi": "Periksa kabel daya dan stopkontak. Periksa power supply dan lakukan penggantian jika terbukti rusak."
    },
    "K02": {
        "nama": "Kerusakan RAM",
        "penyebab": "RAM bermasalah, rusak, kotor, atau tidak terpasang dengan baik pada slot motherboard.",
        "solusi": "Periksa pemasangan RAM, bersihkan konektornya dengan prosedur yang aman, dan lakukan pengujian. Ganti RAM jika rusak."
    },
    "K03": {
        "nama": "Overheating (Panas Berlebihan)",
        "penyebab": "Suhu komponen komputer terlalu tinggi akibat debu, kipas pendingin bermasalah, atau sirkulasi udara tidak lancar.",
        "solusi": "Bersihkan ventilasi dan kipas, periksa sistem pendingin, serta periksa thermal paste prosesor."
    },
    "K04": {
        "nama": "Kerusakan Hard Disk",
        "penyebab": "Media penyimpanan mengalami kerusakan fisik, bad sector, atau gangguan pada kabel dan konektor.",
        "solusi": "Periksa kabel SATA dan konektor. Segera cadangkan data yang masih bisa diakses dan ganti media penyimpanan jika rusak."
    },
    "K05": {
        "nama": "Gangguan Sistem Operasi",
        "penyebab": "Sistem operasi mengalami kerusakan file sistem, kesalahan konfigurasi, malware, atau kegagalan pembaruan.",
        "solusi": "Lakukan pemindaian antivirus, periksa file sistem, perbarui sistem operasi, dan lakukan pemulihan sistem jika diperlukan."
    },
    "K06": {
        "nama": "Kerusakan Motherboard",
        "penyebab": "Motherboard mengalami kerusakan pada jalur sirkuit, konektor, kapasitor, atau komponen pendukung.",
        "solusi": "Periksa kondisi fisik motherboard dan konektornya. Lakukan pemeriksaan lebih lanjut oleh teknisi."
    },
    "K07": {
        "nama": "Gangguan Prosesor (CPU)",
        "penyebab": "Prosesor mengalami gangguan, pemasangan tidak tepat, atau bekerja dengan beban dan suhu yang tidak normal.",
        "solusi": "Periksa pemasangan prosesor dan sistem pendingin. Pantau penggunaan CPU dan mintalah teknisi memeriksa prosesor."
    },
    "K08": {
        "nama": "Kerusakan VGA / Kartu Grafis",
        "penyebab": "Kartu grafis mengalami kerusakan, driver tidak sesuai, atau koneksi kartu grafis bermasalah.",
        "solusi": "Periksa pemasangan kartu grafis, kabel monitor, dan driver VGA. Perbarui driver atau ganti kartu grafis jika rusak."
    },
    "K09": {
        "nama": "Kerusakan Monitor",
        "penyebab": "Monitor mengalami gangguan pada panel layar, kabel koneksi, adaptor daya, atau komponen internal.",
        "solusi": "Periksa kabel daya dan kabel HDMI/VGA. Uji monitor dengan komputer lain untuk memastikan sumber kerusakan."
    },
    "K10": {
        "nama": "Kerusakan Kipas Pendingin",
        "penyebab": "Kipas tidak berputar atau berbunyi berisik akibat debu, kabel terlepas, motor kipas rusak, atau konektor bermasalah.",
        "solusi": "Bersihkan kipas dari debu, periksa kabel dan konektor, serta ganti kipas jika motor mengalami kerusakan."
    },
    "K11": {
        "nama": "Gangguan Jaringan Internet",
        "penyebab": "Adaptor jaringan bermasalah, driver tidak sesuai, konfigurasi jaringan salah, atau perangkat jaringan mengalami gangguan.",
        "solusi": "Periksa koneksi Wi-Fi atau LAN, restart router, periksa konfigurasi jaringan, dan perbarui driver adaptor jaringan."
    },
    "K12": {
        "nama": "Gangguan Aplikasi / Software",
        "penyebab": "Aplikasi mengalami konflik perangkat lunak, file rusak, penggunaan memori berlebihan, atau spesifikasi komputer tidak mencukupi.",
        "solusi": "Tutup aplikasi yang tidak digunakan, periksa penggunaan RAM dan CPU, perbarui aplikasi, serta instal ulang aplikasi jika diperlukan."
    }
}

ATURAN = [
    # Power Supply
    {"gejala": ["G01", "G02"], "kerusakan": "K01", "cf": 0.90},
    {"gejala": ["G07", "G02"], "kerusakan": "K01", "cf": 0.85},

    # RAM
    {"gejala": ["G03", "G04"], "kerusakan": "K02", "cf": 0.85},
    {"gejala": ["G09", "G08"], "kerusakan": "K02", "cf": 0.90},

    # Overheating
    {"gejala": ["G06", "G02"], "kerusakan": "K03", "cf": 0.90},
    {"gejala": ["G06", "G07"], "kerusakan": "K03", "cf": 0.80},

    # Hard Disk
    {"gejala": ["G11", "G12"], "kerusakan": "K04", "cf": 0.90},
    {"gejala": ["G11", "G15"], "kerusakan": "K04", "cf": 0.85},

    # Sistem Operasi
    {"gejala": ["G05", "G12"], "kerusakan": "K05", "cf": 0.80},
    {"gejala": ["G15", "G16"], "kerusakan": "K05", "cf": 0.90},

    # Motherboard
    {"gejala": ["G17", "G18"], "kerusakan": "K06", "cf": 0.90},
    {"gejala": ["G01", "G17"], "kerusakan": "K06", "cf": 0.80},

    # Prosesor
    {"gejala": ["G06", "G19"], "kerusakan": "K07", "cf": 0.90},
    {"gejala": ["G03", "G19"], "kerusakan": "K07", "cf": 0.80},

    # VGA
    {"gejala": ["G14", "G08"], "kerusakan": "K08", "cf": 0.90},
    {"gejala": ["G14", "G13"], "kerusakan": "K08", "cf": 0.85},

    # Monitor
    {"gejala": ["G13", "G08"], "kerusakan": "K09", "cf": 0.90},
    {"gejala": ["G13", "G16"], "kerusakan": "K09", "cf": 0.75},

    # Kipas Pendingin
    {"gejala": ["G07", "G20"], "kerusakan": "K10", "cf": 0.95},
    {"gejala": ["G06", "G20"], "kerusakan": "K10", "cf": 0.85},

    # Jaringan Internet
    {"gejala": ["G10", "G21"], "kerusakan": "K11", "cf": 0.90},
    {"gejala": ["G10", "G22"], "kerusakan": "K11", "cf": 0.90},

    # Aplikasi / Software
    {"gejala": ["G12", "G23"], "kerusakan": "K12", "cf": 0.90},
    {"gejala": ["G05", "G24"], "kerusakan": "K12", "cf": 0.85}
]