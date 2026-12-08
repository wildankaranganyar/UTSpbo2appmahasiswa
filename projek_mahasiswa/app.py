
from flask import Flask, request, jsonify, render_template
import pymysql

app = Flask(__name__)


# ==========================================
# 1. KONFIGURASI DATABASE
# ==========================================

DB_HOST = 'localhost'
DB_USER = 'root'
DB_PASSWORD = ''
DB_NAME = 'kampus'


# ==========================================
# 2. KONEKSI DATABASE
# ==========================================

def get_db_connection():
    return pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        cursorclass=pymysql.cursors.DictCursor
    )


# ==========================================
# 3. ROUTE HALAMAN UTAMA
# ==========================================

@app.route('/')
def index():
    return render_template('index.html')


# ==========================================
# 4. RESTFUL API ENDPOINTS
# ==========================================


# READ - Mengambil semua data mahasiswa
@app.route('/api/mahasiswa', methods=['GET'])
def get_mahasiswa():

    conn = get_db_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM mahasiswa ORDER BY id DESC"
            )

            mahasiswa = cursor.fetchall()

        return jsonify(mahasiswa)

    finally:
        conn.close()


# CREATE - Menambahkan data mahasiswa
@app.route('/api/mahasiswa', methods=['POST'])
def add_mahasiswa():

    data = request.get_json()

    if not data:
        return jsonify({"error": "Data tidak boleh kosong!"}), 400

    conn = get_db_connection()

    try:
        with conn.cursor() as cursor:
            sql = """
                INSERT INTO mahasiswa (nim, nama, jurusan)
                VALUES (%s, %s, %s)
            """

            cursor.execute(
                sql,
                (
                    data['nim'],
                    data['nama'],
                    data['jurusan']
                )
            )

        conn.commit()

        return jsonify({
            "message": "Data berhasil ditambahkan!"
        }), 201

    except Exception as e:
        conn.rollback()

        return jsonify({
            "error": str(e)
        }), 400

    finally:
        conn.close()


# UPDATE - Mengubah data mahasiswa berdasarkan ID
@app.route('/api/mahasiswa/<int:id>', methods=['PUT'])
def update_mahasiswa(id):

    data = request.get_json()
    conn = get_db_connection()

    try:
        with conn.cursor() as cursor:
            sql = """
                UPDATE mahasiswa
                SET nim=%s, nama=%s, jurusan=%s
                WHERE id=%s
            """

            cursor.execute(
                sql,
                (
                    data['nim'],
                    data['nama'],
                    data['jurusan'],
                    id
                )
            )

        conn.commit()

        return jsonify({
            "message": "Data berhasil diubah!"
        })

    finally:
        conn.close()


# DELETE - Menghapus data mahasiswa berdasarkan ID
@app.route('/api/mahasiswa/<int:id>', methods=['DELETE'])
def delete_mahasiswa(id):

    conn = get_db_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "DELETE FROM mahasiswa WHERE id=%s",
                (id,)
            )

        conn.commit()

        return jsonify({
            "message": "Data berhasil dihapus!"
        })

    finally:
        conn.close()


# ==========================================
# 5. MENJALANKAN APLIKASI FLASK
# ==========================================

if __name__ == '__main__':
    app.run(debug=True)
