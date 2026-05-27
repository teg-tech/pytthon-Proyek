import main

def start():
    while True:
        print("ini warung UjiCoba")
        play_again = input('kembali ke menu utama: [y/n] ')
        
        
        if play_again == "y":
            main.menu()
    
if __name__ == '__main__':
    start()