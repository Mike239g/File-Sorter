import tkinter as tk
from tkinter import filedialog, simpledialog, messagebox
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


def Save_Category_Changes():
    try:
        Sorter.Save_Categories()
        return True
    except OSError as error:
        messagebox.showerror(
            "Could not save categories",
            f"The changes could not be saved:\n{error}",
            parent=root,
        )
        return False


def Add_Folder():
    folder_name = simpledialog.askstring("Add folder", "Enter the folder name:", parent=root)
    if folder_name is None:
        return

    folder_name = folder_name.strip()
    if not folder_name:
        messagebox.showwarning("Invalid folder", "Folder name cannot be empty.", parent=root)
        return
    if folder_name in Sorter.carpetas:
        messagebox.showwarning("Folder exists", "That folder is already in the list.", parent=root)
        return

    Sorter.carpetas[folder_name] = []
    if not Save_Category_Changes():
        del Sorter.carpetas[folder_name]
        return

    Refresh_Folder_List()
    folder_list.selection_clear(0, tk.END)
    new_index = folder_list.get(0, tk.END).index(folder_name)
    folder_list.selection_set(new_index)
    folder_list.see(new_index)
    Show_Folder_Extensions()


def Add_File_Extension():
    selection = folder_list.curselection()
    if not selection:
        messagebox.showinfo("Select a folder", "Select a folder before adding an extension.", parent=root)
        return

    folder_name = folder_list.get(selection[0])
    extension = simpledialog.askstring(
        "Add file extension",
        f"Enter an extension for {folder_name} (for example, .txt):",
        parent=root,
    )
    if extension is None:
        return

    extension = extension.strip().lower()
    if not extension:
        messagebox.showwarning("Invalid extension", "Extension cannot be empty.", parent=root)
        return
    if not extension.startswith("."):
        extension = "." + extension
    if extension in Sorter.carpetas[folder_name]:
        messagebox.showwarning("Extension exists", "That extension is already in this folder.", parent=root)
        return

    Sorter.carpetas[folder_name].append(extension)
    if not Save_Category_Changes():
        Sorter.carpetas[folder_name].pop()
        return

    Show_Folder_Extensions()


def Delete_Folder():
    selection = folder_list.curselection()
    if not selection:
        messagebox.showinfo("Select a folder", "Select a folder to delete.", parent=root)
        return

    folder_name = folder_list.get(selection[0])
    original_categories = Sorter.carpetas.copy()
    del Sorter.carpetas[folder_name]
    if not Save_Category_Changes():
        Sorter.carpetas.clear()
        Sorter.carpetas.update(original_categories)
        return

    Refresh_Folder_List()


def Delete_File_Extension():
    folder_selection = folder_list.curselection()
    extension_selection = extension_list.curselection()
    if not folder_selection:
        messagebox.showinfo("Select a folder", "Select a folder first.", parent=root)
        return
    if not extension_selection:
        messagebox.showinfo("Select an extension", "Select an extension to delete.", parent=root)
        return

    folder_name = folder_list.get(folder_selection[0])
    extension_index = extension_selection[0]
    removed_extension = Sorter.carpetas[folder_name].pop(extension_index)
    if not Save_Category_Changes():
        Sorter.carpetas[folder_name].insert(extension_index, removed_extension)
        return

    Show_Folder_Extensions()


def Modify_Folder():
    selection = folder_list.curselection()
    if not selection:
        messagebox.showinfo("Select a folder", "Select a folder to modify.", parent=root)
        return

    folder_index = selection[0]
    old_name = folder_list.get(folder_index)
    new_name = simpledialog.askstring(
        "Modify folder",
        "Enter the new folder name:",
        initialvalue=old_name,
        parent=root,
    )
    if new_name is None:
        return

    new_name = new_name.strip()
    if not new_name:
        messagebox.showwarning("Invalid folder", "Folder name cannot be empty.", parent=root)
        return
    if new_name != old_name and new_name in Sorter.carpetas:
        messagebox.showwarning("Folder exists", "That folder is already in the list.", parent=root)
        return
    if new_name == old_name:
        return

    original_categories = Sorter.carpetas.copy()
    categories = list(Sorter.carpetas.items())
    categories[folder_index] = (new_name, Sorter.carpetas[old_name])
    Sorter.carpetas.clear()
    Sorter.carpetas.update(categories)
    if not Save_Category_Changes():
        Sorter.carpetas.clear()
        Sorter.carpetas.update(original_categories)
        return

    Refresh_Folder_List()
    folder_list.selection_clear(0, tk.END)
    folder_list.selection_set(folder_index)
    folder_list.see(folder_index)
    Show_Folder_Extensions()


def Modify_File_Extension():
    folder_selection = folder_list.curselection()
    extension_selection = extension_list.curselection()
    if not folder_selection:
        messagebox.showinfo("Select a folder", "Select a folder first.", parent=root)
        return
    if not extension_selection:
        messagebox.showinfo("Select an extension", "Select an extension to modify.", parent=root)
        return

    folder_name = folder_list.get(folder_selection[0])
    extension_index = extension_selection[0]
    old_extension = Sorter.carpetas[folder_name][extension_index]
    new_extension = simpledialog.askstring(
        "Modify extension",
        "Enter the new extension (for example, .txt):",
        initialvalue=old_extension,
        parent=root,
    )
    if new_extension is None:
        return

    new_extension = new_extension.strip().lower()
    if not new_extension:
        messagebox.showwarning("Invalid extension", "Extension cannot be empty.", parent=root)
        return
    if not new_extension.startswith("."):
        new_extension = "." + new_extension
    if new_extension != old_extension and new_extension in Sorter.carpetas[folder_name]:
        messagebox.showwarning("Extension exists", "That extension is already in this folder.", parent=root)
        return
    if new_extension == old_extension:
        return

    Sorter.carpetas[folder_name][extension_index] = new_extension
    if not Save_Category_Changes():
        Sorter.carpetas[folder_name][extension_index] = old_extension
        return

    Show_Folder_Extensions()
    extension_list.selection_set(extension_index)
    extension_list.see(extension_index)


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

tk.Label(folder_column, text="Folders", font=('Arial', 11, 'bold')).pack(anchor="w")
folder_list = tk.Listbox(folder_column, exportselection=False, height=7)
folder_list.pack(fill="both", expand=True)
folder_list.bind("<<ListboxSelect>>", Show_Folder_Extensions)
folder_actions = tk.Frame(folder_column)
folder_actions.pack(fill="x", pady=(5, 0))
tk.Button(folder_actions, text="add", command=Add_Folder).pack(side="left", fill="x", expand=True)
tk.Button(folder_actions, text="delete", command=Delete_Folder).pack(side="left", fill="x", expand=True)
tk.Button(folder_actions, text="modify", command=Modify_Folder).pack(side="left", fill="x", expand=True)

tk.Label(extension_column, text="Extensions", font=('Arial', 11, 'bold')).pack(anchor="w")
extension_list = tk.Listbox(extension_column, exportselection=False, height=7)
extension_list.pack(fill="both", expand=True)
extension_actions = tk.Frame(extension_column)
extension_actions.pack(fill="x", pady=(5, 0))
tk.Button(extension_actions, text="add", command=Add_File_Extension).pack(side="left", fill="x", expand=True)
tk.Button(extension_actions, text="delete", command=Delete_File_Extension).pack(side="left", fill="x", expand=True)
tk.Button(extension_actions, text="modify", command=Modify_File_Extension).pack(side="left", fill="x", expand=True)

label2 = tk.Label(root, text="", font=('Arial', 12))
label2.pack(pady=10)
