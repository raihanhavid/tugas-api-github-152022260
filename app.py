from flask import Flask, jsonify, request

app = Flask(__name__)

mahasiswa = [
    {"id": 1, "nama": "Budi", "nim": "152024001", "jurusan": "Informatika"},
    {"id": 2, "nama": "Sari", "nim": "152024002", "jurusan": "Informatika"},
]


def cari_mahasiswa(id_mhs):
    for m in mahasiswa:
        if m["id"] == id_mhs:
            return m
    return None


@app.route("/mahasiswa", methods=["GET"])
def semua_mahasiswa():
    return jsonify(mahasiswa), 200


@app.route("/mahasiswa/<int:id_mhs>", methods=["GET"])
def satu_mahasiswa(id_mhs):
    m = cari_mahasiswa(id_mhs)
    if m is None:
        return jsonify({"error": "Data mahasiswa tidak ditemukan"}), 404
    return jsonify(m), 200


@app.route("/mahasiswa", methods=["POST"])
def tambah_mahasiswa():
    data = request.get_json(silent=True) or {}
    nama = (data.get("nama") or "").strip()
    nim = (data.get("nim") or "").strip()
    jurusan = (data.get("jurusan") or "").strip()

    if not nama or not nim:
        return jsonify({"error": "nama dan nim wajib diisi"}), 400

    id_baru = max((m["id"] for m in mahasiswa), default=0) + 1
    mhs = {"id": id_baru, "nama": nama, "nim": nim, "jurusan": jurusan}
    mahasiswa.append(mhs)
    return jsonify(mhs), 201


@app.route("/mahasiswa/<int:id_mhs>", methods=["PUT"])
def update_mahasiswa(id_mhs):
    m = cari_mahasiswa(id_mhs)
    if m is None:
        return jsonify({"error": "Data mahasiswa tidak ditemukan"}), 404

    data = request.get_json(silent=True) or {}
    if "nama" in data and str(data["nama"]).strip():
        m["nama"] = str(data["nama"]).strip()
    if "nim" in data and str(data["nim"]).strip():
        m["nim"] = str(data["nim"]).strip()
    if "jurusan" in data:
        m["jurusan"] = str(data["jurusan"]).strip()
    return jsonify(m), 200


@app.route("/mahasiswa/<int:id_mhs>", methods=["DELETE"])
def hapus_mahasiswa(id_mhs):
    m = cari_mahasiswa(id_mhs)
    if m is None:
        return jsonify({"error": "Data mahasiswa tidak ditemukan"}), 404

    mahasiswa.remove(m)
    return jsonify({"pesan": f"Data mahasiswa id {id_mhs} berhasil dihapus"}), 200


if __name__ == "__main__":
    app.run(debug=True)
