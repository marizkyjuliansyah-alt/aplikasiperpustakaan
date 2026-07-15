import streamlit as st
import pandas as pd

# Judul
st.title("📚🏛️ Sistem Peminjaman Buku")
st.markdown("### Hitung denda keterlambatan pengembalian buku")

# Input
nama = st.text_input("👤 Nama Peminjam")
nim = st.text_input("🆔 NIM")
judul = st.text_input("📖 Judul Buku")
lama = st.number_input("📅 Lama Peminjaman (Hari)", min_value=1)

# Tombol
if st.button("📄 Hitung Denda"):

    if lama > 7:
        terlambat = lama - 7
        denda = terlambat * 2000
    else:
        terlambat = 0
        denda = 0

    # Tabel
    data = pd.DataFrame({
        "Keterangan": [
            "Nama",
            "NIM",
            "Judul Buku",
            "Lama Pinjam",
            "Hari Terlambat",
            "Total Denda"
        ],
        "Hasil": [
            nama,
            nim,
            judul,
            f"{lama} Hari",
            f"{terlambat} Hari",
            f"Rp {denda:,.0f}"
        ]
    })

    st.subheader("📋 Data Peminjaman")
    st.table(data)

    if terlambat == 0:
        st.success("✅ Terima kasih telah mengembalikan buku tepat waktu.")
    else:
        st.error("⚠️ Silakan membayar denda sebelum melakukan peminjaman kembali.")