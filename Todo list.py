from traceback import print_tb

kegiatan = []

while True :
    print("\nApplikasi To Do List")
    todo = input("Kegiatan Hari Ini (ketik 'selesai' jika sudah & ketik 'check' jika ada kegiatan yang sudah dilakukan) : ")
    if todo.lower() == "selesai":
        break
    elif todo.lower() == "check":
        if not kegiatan :
            print("Anda Belum Memasukkan Kegiatan Silahkan Masukkan Kegitan Terlebih Dahulu")
        else :
            try :
                print("Kegiatan Yang Belum Anda Lakukan : ")
                for i, item in enumerate(kegiatan, start=1) :
                    print(f"{i}. {item}")
                hapus = int(input("Ketik Angka Kegiatan Yang Sudah Kamu Lakukan : "))
                index = hapus - 1
                if 0 <= index < len(kegiatan):
                    print(f"Kegiatan Yang Sudah Kamu Lakukan Adalah '{kegiatan.pop(index)}' Semangat Untuk Menyelesaikan Kegiatan Yang Lainnya Juga 🫡")
                else :
                    print(f"Angka Yang Anda Masukkan {index} Tidak Ada Dilist Kegitan")
            except ValueError:
                print("Harap Yang Diinputkan Hanya Angka Tidak Boleh Huruf Dan Simbol")
    else :
        kegiatan.append(todo)

    print("\n Daftar Kegiatan")
    for i, item in enumerate(kegiatan, start=1):
        print(f"{i}. {item}")