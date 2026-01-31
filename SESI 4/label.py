import tkinter as tk # import library tkinter

# Membuat window utama / jendela utama
window = tk.Tk()
# Membuat judul dari window
window.title("Label")
# Membuat ukuran dari windowsnya
window.geometry("300x200") #panjang x lebar dalam satuan pixels (px)


# Label
label = tk.Label(window, text="Siapa saya")
label.pack()

window.mainloop()