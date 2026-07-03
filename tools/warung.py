import main
from services import db

def add():
     kode_barang = input('kode_barang: ')
     nama_barang = input('nama_barang: ')
     harga_barang = int(input('masukkan harga barang: '))
     stok_barang = int(input('stok_barang: '))

     db.insert_item(kode_barang, nama_barang, harga_barang, stok_barang)

def check():
    items = db.fetch_item()
    for item in items:
        print(item)


def start():
    while True:
        menu = int(input('\n1.tambah barang\n2. check barang\n3. kembali\n'))

        if menu == 1:
            add()
        elif menu ==2:
            check()
        elif menu ==3:
            main.menu()
        else:
            break
    
if __name__ == '__main__':
    start()