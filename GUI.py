import tkinter as tk
from tkinter import filedialog
import FileSorter as Sorter

root = tk.Tk()
root.title("File Sorter")
root.geometry("600x400")


def Ask_Path():
    path = filedialog.askdirectory()

    if path:
        selected_path.set(path)
        label2.config(text=path)


def Sort_Files():
    path = selected_path.get()

    if not path:
        return

    archivos = Sorter.Leer_Archivos(path)
    Sorter.Generar_Carpetas(path)
    Sorter.Organizar_Archivos(archivos, path)
    label2.config(text=f'Files in {path} have been sorted')


def Run():
    root.mainloop()

selected_path = tk.StringVar()

label = tk.Label(root, text="File Sorter", font=('Arial', 18))
label.pack(padx = 100, pady=20)


button = tk.Button(root, text="Search for a directory", font=('Arial', 16), command = Ask_Path)
button.pack()

button2 = tk.Button(root, text="Sort files", font=('Arial', 16), command = Sort_Files)
button2.pack(pady=20)

label2 = tk.Label(root, text="", font=('Arial', 12))
label2.pack(pady=10)