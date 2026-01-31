import tkinter as tk # import library tkinter

window = tk.Tk()
window.title("App GUI")
window.geometry("300x200")

# Label 1
label_nama = tk.Label(window, text="Nama: ")
label_nama.grid(row = 0, column = 0)

entry_nama = tk.Entry(window)
entry_nama.grid(row = 0, column = 1)

# label email
label_email = tk.Label(window, text="Email: ")
label_email.grid(row = 1, column=0)

# Label 2
entry_email = tk.Entry(window)
entry_email.grid(row = 1, column = 1)

window.mainloop()
# convert GUI ke EXE