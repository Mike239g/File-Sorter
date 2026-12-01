import tkinter as tk
from tkinter import filedialog

root = tk.Tk()

root.title("File Sorter")

root.geometry("600x400")

label = tk.Label(root, text="File Sorter", font=('Arial', 18))
label.pack(padx = 100, pady=20)


def Ask_Path():
    # Pedimos una ruta
    path = filedialog.askdirectory()
    label2.config(text=path)
    return(path)


"""def Sort_Files(path: str):
    if path == "":
        return False
    else:
        return True"""


button = tk.Button(root, text="Search for a directory", font=('Arial', 16), command = Ask_Path)
button.pack()

button2 = tk.Button(root, text="Sort files", font=('Arial', 16), command = Ask_Path)
button2.pack(pady=20)

label2 = tk.Label(root, text="", font=('Arial', 12))
label2.pack(pady=10)

root.mainloop()
