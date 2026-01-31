import tkinter as tk
from tkinter import messagebox # untuk popup eror

window = tk.Tk()
window.title("Eror handling Demo")

def hitung():
    try:
        a = float(entry_1.get())
        b = float(entry_2.get())
        hasil = a/b
        label_hasil.config(text=f"Hasil: {hasil}")
    except ValueError:
        messagebox.showerror("Input salah", "Harap masukkan Angka yang valid")
    except ZeroDivisionError:
        messagebox.showerror("Error Matematika", "Tidak Bisa membagi dengan Nol")


# Input Angka
entry_1 = tk.Entry(window, width=20) #satuan cm
entry_1.pack(pady=5)

entry_2 = tk.Entry(window, width=20) #satuan cm
entry_2.pack(pady=5)

button = tk.Button(window, text = "Hitung", command = hitung)
button.pack(pady=5)

#label hasil
label_hasil = tk.Label(window, text="Masukkan 2 angka Lalu Klik Hitung")
label_hasil.pack(pady=5)

window.mainloop()
