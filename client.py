import requests

BASE_URL = "http://127.0.0.1:5000/mahasiswa"
TIMEOUT = 10


def tampilkan_mahasiswa(m):
    print(f"  ID      : {m['id']}")
    print(f"  Nama    : {m['nama']}")
    print(f"  NIM     : {m['nim']}")
    print(f"  Jurusan : {m['jurusan']}")
    print("  " + "-" * 30)


def ambil_semua():
    try:
        r = requests.get(BASE_URL, timeout=TIMEOUT)
    except requests.exceptions.RequestException:
        print("Gagal terhubung ke API. Pastikan app.py sudah berjalan.")
        return

    if r.status_code == 200:
        data = r.json()
        print(f"\nTotal mahasiswa: {len(data)}")
        for m in data:
            tampilkan_mahasiswa(m)
    else:
        print(f"Terjadi kesalahan. Status code: {r.status_code}")


def ambil_satu(id_mhs):
    try:
        r = requests.get(f"{BASE_URL}/{id_mhs}", timeout=TIMEOUT)
    except requests.exceptions.RequestException:
        print("Gagal terhubung ke API. Pastikan app.py sudah berjalan.")
        return

    if r.status_code == 200:
        print()
        tampilkan_mahasiswa(r.json())
    elif r.status_code == 404:
        print(f"Data mahasiswa dengan id {id_mhs} tidak ditemukan.")
    else:
        print(f"Terjadi kesalahan. Status code: {r.status_code}")


def tambah_mahasiswa():
    nama = input("Nama      : ").strip()
    nim = input("NIM       : ").strip()
    jurusan = input("Jurusan   : ").strip()

    try:
        r = requests.post(
            BASE_URL,
            json={"nama": nama, "nim": nim, "jurusan": jurusan},
            timeout=TIMEOUT,
        )
    except requests.exceptions.RequestException:
        print("Gagal terhubung ke API. Pastikan app.py sudah berjalan.")
        return

    if r.status_code == 201:
        print("\nData berhasil ditambahkan:")
        tampilkan_mahasiswa(r.json())
    elif r.status_code == 400:
        print("Nama dan NIM wajib diisi.")
    else:
        print(f"Terjadi kesalahan. Status code: {r.status_code}")


def hapus_mahasiswa(id_mhs):
    try:
        r = requests.delete(f"{BASE_URL}/{id_mhs}", timeout=TIMEOUT)
    except requests.exceptions.RequestException:
        print("Gagal terhubung ke API. Pastikan app.py sudah berjalan.")
        return

    if r.status_code == 200:
        print(r.json()["pesan"])
    elif r.status_code == 404:
        print(f"Data mahasiswa dengan id {id_mhs} tidak ditemukan.")
    else:
        print(f"Terjadi kesalahan. Status code: {r.status_code}")


def main():
    while True:
        print("\n=== MENU DATA MAHASISWA ===")
        print("1. Lihat semua mahasiswa")
        print("2. Cari mahasiswa berdasarkan id")
        print("3. Tambah mahasiswa")
        print("4. Hapus mahasiswa")
        print("5. Keluar")
        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            ambil_semua()
        elif pilihan == "2":
            id_mhs = input("Masukkan id: ").strip()
            if id_mhs.isdigit():
                ambil_satu(int(id_mhs))
            else:
                print("Id harus berupa angka.")
        elif pilihan == "3":
            tambah_mahasiswa()
        elif pilihan == "4":
            id_mhs = input("Masukkan id yang akan dihapus: ").strip()
            if id_mhs.isdigit():
                hapus_mahasiswa(int(id_mhs))
            else:
                print("Id harus berupa angka.")
        elif pilihan == "5":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()
