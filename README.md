# Tugas Praktikum: API, Git, dan GitHub

- **Nama:** Muhammad Raihan Havid
- **NIM:** 152022260

## Deskripsi
Program ini terdiri dari dua bagian. `app.py` adalah REST API sederhana dengan Flask untuk mengelola data mahasiswa. Data disimpan di list Python dan dikirim dalam format JSON. `client.py` adalah program terminal yang memanggil API tersebut menggunakan `requests` untuk menampilkan, mencari, menambah, dan menghapus data mahasiswa.

## Daftar Endpoint

| Method | URL | Fungsi | Status Code |
|---|---|---|---|
| GET | `/mahasiswa` | Menampilkan semua data | 200 |
| GET | `/mahasiswa/<id>` | Menampilkan satu data | 200, 404 jika id tidak ada |
| POST | `/mahasiswa` | Menambah data dari JSON body | 201, 400 jika nama atau nim kosong |
| PUT | `/mahasiswa/<id>` | Memperbarui data | 200, 404 jika id tidak ada |
| DELETE | `/mahasiswa/<id>` | Menghapus data | 200, 404 jika id tidak ada |

## Cara Menjalankan

1. Buat virtual environment dan install library:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install flask requests
   ```
2. Jalankan API di terminal pertama:
   ```
   python app.py
   ```
   Buka `http://127.0.0.1:5000/mahasiswa` di browser untuk melihat data JSON.
3. Jalankan client di terminal kedua:
   ```
   python client.py
   ```

## Screenshot

### Hasil API di browser
![Hasil API di browser](OutputApp.png)

### Hasil client.py di terminal
![Hasil client.py](OutputClient.png)
![Hasil client.py 2](OutputClient2.png)
![Hasil client.py 3](OutputClient3.png)
