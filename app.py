import streamlit as st
import pandas as pd

from knowledge_base import GEJALA, KERUSAKAN, ATURAN
from inference import diagnosis


# =====================================
# KONFIGURASI HALAMAN
# =====================================

st.set_page_config(
    page_title="Sistem Pakar Komputer",
    page_icon="💻",
    layout="wide"
)


# =====================================
# SESSION STATE
# =====================================

if "riwayat" not in st.session_state:
    st.session_state.riwayat = []

if "hasil_diagnosis" not in st.session_state:
    st.session_state.hasil_diagnosis = None

if "aturan_aktif" not in st.session_state:
    st.session_state.aturan_aktif = []

if "gejala_dipilih" not in st.session_state:
    st.session_state.gejala_dipilih = []


# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("💻 Sistem Pakar")

st.sidebar.write(
    "Diagnosis Kerusakan Komputer"
)

menu = st.sidebar.selectbox(
    "Menu Navigasi",
    [
        "Beranda",
        "Konsultasi",
        "Riwayat",
        "Informasi Gejala",
        "Informasi Kerusakan"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    "Metode yang digunakan:\n\n"
    "1. Forward Chaining\n"
    "2. Certainty Factor"
)


# =====================================
# BERANDA
# =====================================

if menu == "Beranda":

    st.title(
        "💻 Sistem Pakar Diagnosis Kerusakan Komputer"
    )

    st.write(
        "Selamat datang di aplikasi Sistem Pakar "
        "Diagnosis Kerusakan Komputer."
    )

    st.write(
        "Aplikasi ini membantu pengguna mengetahui "
        "kemungkinan kerusakan komputer berdasarkan "
        "gejala yang dialami."
    )

    st.markdown("---")

    st.header("Statistik Sistem")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Jumlah Gejala",
        len(GEJALA)
    )

    col2.metric(
        "Jumlah Aturan",
        len(ATURAN)
    )

    col3.metric(
        "Jenis Kerusakan",
        len(KERUSAKAN)
    )

    st.markdown("---")

    st.header("Tentang Sistem")

    st.write(
        """
        Sistem ini menggunakan dua metode kecerdasan buatan:

        **1. Forward Chaining**

        Metode penalaran yang dimulai dari fakta atau
        gejala yang dipilih pengguna untuk menemukan
        kemungkinan jenis kerusakan komputer.

        **2. Certainty Factor**

        Metode untuk menghitung tingkat keyakinan
        terhadap hasil diagnosis berdasarkan nilai
        kepercayaan pada setiap aturan.
        """
    )

    st.success(
        "Silakan pilih menu Konsultasi untuk memulai diagnosis."
    )


# =====================================
# KONSULTASI
# =====================================

elif menu == "Konsultasi":

    st.title("🔍 Konsultasi Kerusakan Komputer")

    st.write("Pilih gejala yang dialami komputer Anda.")

    pilihan = []

    st.subheader("Daftar Gejala")

    col1, col2 = st.columns(2)

    for index, (kode, nama) in enumerate(GEJALA.items()):

        if index % 2 == 0:
            with col1:
                if st.checkbox(f"{kode} - {nama}", key=f"cek_{kode}"):
                    pilihan.append(kode)
        else:
            with col2:
                if st.checkbox(f"{kode} - {nama}", key=f"cek_{kode}"):
                    pilihan.append(kode)

    st.write(f"Jumlah gejala dipilih: {len(pilihan)}")

    if st.button("🔎 PROSES DIAGNOSIS", use_container_width=True):

        if len(pilihan) == 0:
            st.warning("Silakan pilih gejala terlebih dahulu.")

        else:
            try:
                hasil, aturan_aktif = diagnosis(pilihan)

                if hasil:

                    st.session_state.hasil_diagnosis = hasil
                    st.session_state.aturan_aktif = aturan_aktif
                    st.session_state.gejala_dipilih = pilihan

                    st.session_state.riwayat.append({
                        "Waktu": pd.Timestamp.now().strftime("%d-%m-%Y %H:%M:%S"),
                        "Gejala": ", ".join(pilihan),
                        "Diagnosis": hasil["nama"],
                        "Keyakinan": f'{hasil["cf"]:.2f}%'
                    })

                    st.success("Diagnosis berhasil!")

                    st.subheader("Hasil Diagnosis")

                    st.success(hasil["nama"])

                    st.metric(
                        "Tingkat Keyakinan",
                        f'{hasil["cf"]:.2f}%'
                    )

                    st.write("**Penyebab:**")
                    st.write(hasil["penyebab"])

                    st.write("**Solusi:**")
                    st.info(hasil["solusi"])

                    st.subheader("Aturan yang Aktif")

                    for aturan in aturan_aktif:
                        st.write(
                            f'{aturan["gejala"]} → {aturan["kerusakan"]}'
                        )

                else:
                    st.warning(
                        "Belum ditemukan aturan yang cocok dengan gejala tersebut."
                    )

            except Exception as e:
                st.error(f"Terjadi kesalahan: {e}")

# =====================================
# RIWAYAT DIAGNOSIS
# =====================================

elif menu == "Riwayat":

    st.title("📚 Riwayat Diagnosis")

    st.write(
        "Berikut adalah daftar hasil konsultasi "
        "yang telah dilakukan."
    )

    if st.session_state.riwayat:

        df = pd.DataFrame(
            st.session_state.riwayat
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:

            csv = df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="📥 Download Riwayat CSV",
                data=csv,
                file_name="riwayat_diagnosis.csv",
                mime="text/csv",
                use_container_width=True
            )

        with col2:

            if st.button(
                "🗑️ Hapus Semua Riwayat",
                use_container_width=True
            ):

                st.session_state.riwayat = []

                st.rerun()

    else:

        st.info(
            "Belum ada riwayat diagnosis. "
            "Silakan lakukan konsultasi terlebih dahulu."
        )


# =====================================
# INFORMASI GEJALA
# =====================================

elif menu == "Informasi Gejala":

    st.title("📖 Informasi Gejala Komputer")

    st.write(
        "Berikut merupakan daftar gejala "
        "yang digunakan dalam sistem pakar."
    )

    data_gejala = []

    for kode, nama in GEJALA.items():

        data_gejala.append({
            "Kode Gejala": kode,
            "Nama Gejala": nama
        })

    df_gejala = pd.DataFrame(
        data_gejala
    )

    st.dataframe(
        df_gejala,
        use_container_width=True,
        hide_index=True
    )


# =====================================
# INFORMASI KERUSAKAN
# =====================================

elif menu == "Informasi Kerusakan":

    st.title("🛠️ Informasi Jenis Kerusakan")

    st.write(
        "Berikut adalah daftar jenis kerusakan "
        "komputer beserta penyebab dan solusinya."
    )

    for kode, data in KERUSAKAN.items():

        with st.expander(
            f'{kode} - {data["nama"]}'
        ):

            st.write(
                "**Penyebab:**"
            )

            st.write(
                data["penyebab"]
            )

            st.write(
                "**Solusi:**"
            )

            st.write(
                data["solusi"]
            )


# =====================================
# FOOTER
# =====================================

st.sidebar.markdown("---")

st.sidebar.caption(
    "Sistem Pakar Diagnosis Kerusakan Komputer"
)

st.sidebar.caption(
    "Forward Chaining & Certainty Factor"
)