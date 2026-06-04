import time
import sys

user_password = [['abrisam', '123'], ['adam', '231']]

def login():
    print("\n Masuk ke akun anda")
    max_attempts = 3

    for attempt in range(max_attempts):
        print(f"Percobaan {attempt + 1}/{max_attempts}")

        user = input("Masukkan username: ")
        password = input("Masukkan Password: ")

        login_berhasil = False
        for data in user_password:
            if user == data[0] and password == data[1]:
                login_berhasil = True
                break

        if login_berhasil:
            print("\n Memproses login anda... \n")
            time.sleep(1)
            print(f"\n Selamat datang, {user}! \n")
            time.sleep(1)
            menu_user(user)
            return True
        else:
            sisa_coba = max_attempts - (attempt + 1)
            if sisa_coba > 0:
                print(f"\n Login gagal! Sisa percobaan: {sisa_coba}\n")
                time.sleep(1)
            else:
                print("\n Login gagal! Anda telah melebihi batas percobaan.\n")
                time.sleep(1)
                print(" Program dihentikan. Silakan coba lagi nanti.\n")
                time.sleep(1)
                sys.exit()

def register():
    print("\nDaftarkan akun baru")
    new_user = input("Masukkan username baru: ")
    new_pass = input("Masukkan password baru: ")

    for data in user_password:
        if new_user == data[0]:
            print("\n Memproses pendaftaran anda... \n")
            time.sleep(1)
            print("\n Username sudah terdaftar, coba username lain\n")
            time.sleep(1)
            return

    user_password.append([new_user, new_pass])
    print("\n Memproses pendaftaran anda... \n")
    time.sleep(1)
    print("Akun berhasil dibuat! Username: {}".format(new_user))
    time.sleep(1)

def menu_user(username):
    print("\n Halo, {} ".format(username))
    print("\nIni tanda kalau anda berhasil login sebagai {}".format(username))
    print("\n 1. Exit")
    masuk = input("Ketik 1 untuk kembali ke halaman utama: ")
    if masuk == "1":
        print("\n Kembali ke halaman utama \n")
        time.sleep(1)
        return
    else:
        print("\nPilihan tidak valid")

def main():
    while True:
        print("\n Selamat Datang Di Halaman Login CRUD \n")
        print("1. Login")
        print("2. Register")
        print("3. Exit")
        pilih = input("Masukkan Pilihan: ")

        if pilih == "1":
            login()
        elif pilih == "2":
            register()
        elif pilih == "3":
            print("\nTerimakasih telah menggunakan sistem ini")
            time.sleep(1)
            break
        else:
            print("\nPilihan tidak valid")

main()