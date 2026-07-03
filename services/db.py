import mysql.connector

db = mysql.connector.connect(
    host='localhost',
    user='root',
    password='',
    database='mini' 
)

def insert_item(kode_barang, nama_barang, harga_barang, stok_barang):
    cursor = db.cursor()
    cursor.execute("INSERT INTO barang (kode_barang, nama_barang, harga_barang, stok_barang) VALUES (%s, %s, %s, %s)", ((kode_barang, nama_barang, harga_barang, stok_barang)))
    db.commit()
    if cursor.rowcount > 0:
        print("\ndata berhasil dimasukkan\n") 
    else:
        print('\ndata anda gagal dimasukkan\n')

def fetch_item():
    cursor = db.cursor()
    cursor.execute("SELECT * FROM barang")
    return cursor.fetchall()