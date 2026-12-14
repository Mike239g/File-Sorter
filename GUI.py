import tkinter as tk
from tkinter import filedialog
import FileSorter as Sorter

root = tk.Tk()
root.title("File Sorter")
root.geometry("600x400")
root.minsize(480, 360)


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
    Sorter.Generate_Folders(path)
    Sorter.Sort_Files(archivos, path)
    label2.config(text=f'Files in {path} have been sorted')


def Toggle_Folder_Manager():
    if manager_frame.winfo_manager():
        manager_frame.pack_forget()
        manager_button.config(text="Manage Folders")
        root.geometry("600x400")
        return

    manager_button.config(text="Hide Folders")
    root.geometry("600x560")
    manager_frame.pack(fill="both", expand=True, padx=30, pady=10)
    Refresh_Folder_List()


def Refresh_Folder_List():
    folder_list.delete(0, tk.END)
    for folder_name in Sorter.carpetas:
        folder_list.insert(tk.END, folder_name)

    if Sorter.carpetas:
        folder_list.selection_set(0)
        Show_Folder_Extensions()
    else:
        extension_list.delete(0, tk.END)


def Show_Folder_Extensions(_event=None):
    selection = folder_list.curselection()
    extension_list.delete(0, tk.END)
    if not selection:
        return

    folder_name = folder_list.get(selection[0])
    for extension in Sorter.carpetas.get(folder_name, []):
        extension_list.insert(tk.END, extension)


def Run():
    root.mainloop()

selected_path = tk.StringVar()

label = tk.Label(root, text="File Sorter", font=('Arial', 18))
label.pack(padx = 100, pady=20)


button = tk.Button(root, text="Search for a directory", font=('Arial', 16), command = Ask_Path)
button.pack()

button2 = tk.Button(root, text="Sort files", font=('Arial', 16), command = Sort_Files)
button2.pack(pady=20)

manager_button = tk.Button(root, text="Manage Folders", font=('Arial', 14), command=Toggle_Folder_Manager)
manager_button.pack()

manager_frame = tk.Frame(root)

folder_column = tk.Frame(manager_frame)
folder_column.pack(side="left", fill="both", expand=True, padx=(0, 5))
extension_column = tk.Frame(manager_frame)
extension_column.pack(side="left", fill="both", expand=True, padx=(5, 0))

tk.Label(folder_column, text="Carpetas", font=('Arial', 11, 'bold')).pack(anchor="w")
folder_list = tk.Listbox(folder_column, exportselection=False, height=7)
folder_list.pack(fill="both", expand=True)
folder_list.bind("<<ListboxSelect>>", Show_Folder_Extensions)

tk.Label(extension_column, text="Extensiones", font=('Arial', 11, 'bold')).pack(anchor="w")
extension_list = tk.Listbox(extension_column, exportselection=False, height=7)
extension_list.pack(fill="both", expand=True)

label2 = tk.Label(root, text="", font=('Arial', 12))
label2.pack(pady=10)
