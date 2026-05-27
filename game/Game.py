import random
import main

def start():
   while True:
      bentuk_goa = "|_|"
      goa_kosong = [bentuk_goa] * 4
      
      tegar_position = random.randint(1, 4)
      
      goa = goa_kosong.copy()
      goa[tegar_position -1] = "|<_>|"
      
      goa_kosong = " ".join(goa_kosong)
      goa = " ".join(goa)
      
      print(f'coba perhatikan goa dibawah ini\n\n{goa_kosong}\n')
      
      pilihan_user = int(input("menurut kamu dimana dia posisinya berada [1 / 2 / 3 / 4]: "))
      
      if pilihan_user == tegar_position:
         print(f"\n{goa}\n\nselamat kamu menang!!")
      else:
         print(f"\n{goa}\n\nBRUAKAKAAKA KALAHHHH!!")        
      play_again = input(f"\n\napakah ingin melanjutkan Gamenya lagi? [y / n] ")
      if play_again == "n":
         main.menu()
        
   
if __name__ == '__main__':
   start()