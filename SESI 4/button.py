import tkinter as tk # import library tkinter


def sapa():
    print ("halo teman-teman")
# Membuat window utama / jendela utama
window = tk.Tk()
# Membuat judul dari window
window.title("Program Sapa")
# Membuat ukuran dari windowsnya
window.geometry("300x150") #panjang x lebar dalam satuan pixels (px)


# Label
label = tk.Label(window, text="app Sapa")
label.pack(padx=5) #ada pad x dan pad y untuk mengatur jarak ke sumbu

tombol = tk.Button(window, text = "Klik Saya", command = sapa)
tombol.pack()
window.mainloop()