import tkinter as tk # import library tkinter

# Membuat window utama / jendela utama
window = tk.Tk()
# Membuat judul dari window
window.title("Form Sederhana")
# Membuat ukuran dari windowsnya
window.geometry("300x150") #panjang x lebar dalam satuan pixels (px)

def sapa():
    nama = entry.get()
    # print (f"halo {nama}") # muncul di terminal
    label_hasil.config(text=f"Halo {nama}") # muncul di window

# Label
label = tk.Label(window, text="Masukkan Nama: ")
label.pack #ada pad x dan pad y untuk mengatur jarak ke sumbu

entry = tk.Entry(window)
entry.pack()

tombol = tk.Button(window, text="Sapa saya", command=sapa)
tombol.pack()

label_hasil = tk.Label(window, text="")
label_hasil.pack()
window.mainloop()