basis_pengetahuan = {
    "Kerusakan RAM": {
        "gejala": ["sering_bluescreen", "bunyi_beep_berulang", "sering_hang"],
        "solusi": "Coba cabut RAM, bersihkan pin kuningnya dengan penghapus pensil, dan pasang kembali ke slot yang berbeda."
    },
    "Masalah Overheat (Prosesor)": {
        "gejala": ["laptop_tiba_tiba_mati", "kipas_berisik", "suhu_bawah_panas"],
        "solusi": "Bersihkan debu pada kipas/heatsink dan ganti thermal paste pada prosesor."
    },
    "Kerusakan Harddisk/SSD": {
        "gejala": ["booting_sangat_lama", "muncul_pesan_disk_error", "file_sering_corrupt"],
        "solusi": "Segera backup data penting Anda, periksa kesehatan disk dengan software (seperti CrystalDiskInfo), dan pertimbangkan ganti ke SSD baru."
    },
    "Baterai Bocor/Rusak": {
        "gejala": ["cepat_habis_daya", "hanya_nyala_saat_dicharge", "indikator_baterai_silang"],
        "solusi": "Lepas baterai (jika bisa dilepas) dan gunakan charger langsung, atau segera ganti baterai dengan yang baru."
    },
    "Kerusakan Keyboard": {
        "gejala": ["tombol_tertekan_sendiri", "beberapa_tombol_mati", "bunyi_beep_saat_ngetik"],
        "solusi": "Bersihkan sela-sela keyboard dari debu, gunakan keyboard eksternal sementara waktu, atau ganti hardware keyboard laptop."
    }
}

bank_pertanyaan = [
    ("sering_bluescreen", "Apakah laptop sering muncul Blue Screen (BSOD)?"),
    ("bunyi_beep_berulang", "Apakah terdengar bunyi 'beep' saat laptop dinyalakan?"),
    ("sering_hang", "Apakah sistem sering membeku (hang) secara tiba-tiba?"),
    ("laptop_tiba_tiba_mati", "Apakah laptop sering mati mendadak saat digunakan?"),
    ("kipas_berisik", "Apakah suara kipas terdengar sangat kencang/berisik?"),
    ("suhu_bawah_panas", "Apakah bagian bawah laptop terasa sangat panas?"),
    ("booting_sangat_lama", "Apakah proses masuk ke Windows/OS sangat lambat?"),
    ("muncul_pesan_disk_error", "Apakah sering muncul pesan 'Disk Error' atau 'No Bootable Device'?"),
    ("file_sering_corrupt", "Apakah file yang disimpan sering rusak atau tidak bisa dibuka?"),
    ("cepat_habis_daya", "Apakah persentase baterai berkurang sangat cepat?"),
    ("hanya_nyala_saat_dicharge", "Apakah laptop mati jika charger dicabut?"),
    ("indikator_baterai_silang", "Apakah ada tanda silang merah pada ikon baterai?"),
    ("tombol_tertekan_sendiri", "Apakah ada karakter yang muncul sendiri saat mengetik?"),
    ("beberapa_tombol_mati", "Apakah ada beberapa tombol keyboard yang tidak berfungsi?"),
    ("bunyi_beep_saat_ngetik", "Apakah terdengar bunyi beep saat menekan tombol tertentu?")
]

def jalankan_sistem_pakar():
    print("=" * 50)
    print("   SISTEM PAKAR DIAGNOSA KERUSAKAN LAPTOP")
    print("=" * 50)
    print("Jawablah pertanyaan berikut dengan 'y' (Ya) atau 't' (Tidak).\n")

    gejala_user = []

    for kode_gejala, pertanyaan in bank_pertanyaan:
        while True:
            jawaban = input(f"{pertanyaan} (y/t): ").lower()
            
            if jawaban in ['y', 't']:
                break
            else:
                print(">> Input tidak valid! Harap masukkan 'y' untuk Ya atau 't' untuk Tidak.")
        
        if jawaban == 'y':
            gejala_user.append(kode_gejala)

    print("\n" + "=" * 50)
    print("                 HASIL DIAGNOSA")
    print("=" * 50)

    daftar_hasil = []
    
    for nama_kerusakan, detail in basis_pengetahuan.items():
        syarat_gejala = detail["gejala"]
        
        if all(g in gejala_user for g in syarat_gejala):
            daftar_hasil.append((nama_kerusakan, detail["solusi"]))

    if daftar_hasil:
        print("Berdasarkan gejala yang Anda masukkan, kemungkinan besar terjadi:\n")
        for index, (kerusakan, solusi) in enumerate(daftar_hasil, start=1):
            print(f"{index}. Kerusakan : {kerusakan}")
            print(f"   Solusi    : {solusi}\n")
    else:
        print("Gejala tidak mencukupi untuk mendiagnosa kerusakan spesifik.")
        print("Sistem tidak mendeteksi adanya kerusakan mayor berdasarkan database kami, atau gejala terlalu acak.")

    print("=" * 50)

if __name__ == "__main__":
    jalankan_sistem_pakar()