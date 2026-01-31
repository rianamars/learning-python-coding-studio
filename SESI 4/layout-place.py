import tkinter as tk # import library tkinter

window = tk.Tk()
window.title("App GUI")
window.geometry("400x300")

button_1 = tk.Button(window, text="Tombol di posisi x = 30, y=50")
button_1.place(x=30, y=50)

button_2 = tk.Button(window, text="Tombol di posisi x = 150, y=120")
button_2.place(x=150, y=120)

window.mainloop()