# File Sorter

File Sorter is a Python desktop application built with Tkinter. It moves files from a selected directory into folders based on their filename extensions.

## Features

- Choose a directory using the system folder picker.
- Sort files located directly inside the selected directory. Subdirectories are not scanned.
- Create destination folders automatically when sorting.
- Match extensions without case sensitivity. Files whose extensions do not match a configured category go into the fallback `otros` folder.
- Manage categories in the **Manage Folders** panel. Select a folder to see its extensions, then use **add**, **delete**, or **modify** to manage folders and extensions.
- Save category changes in `categories.json` beside the application files and load them again when the application starts.
- Show a completion message after sorting.

The initial categories are:

| Destination folder | Extensions |
| --- | --- |
| `Pdf files` | `.pdf` |
| `images` | `.png`, `.jpg`, `.webp` |
| `Hojas de calculo` | `.xlsx`, `.csv` |

The `otros` fallback folder is created automatically and is not managed as a category in the current interface.

## Run the application

Python 3 is required. Tkinter is included with most standard Python installations.

From the project directory, run:

```bash
python main.py
```

## Category configuration

`categories.json` stores the folder names and their extension lists. If this file does not exist or cannot be read as a valid category mapping, the application starts with the initial categories above. Changes made with the category controls are saved to this file.

## Project files

- `main.py`: application entry point.
- `GUI.py`: Tkinter window and category management controls.
- `FileSorter.py`: file listing, destination folder creation, sorting, and category configuration loading/saving.
- `categories.json`: saved category configuration, created when the first category change is saved.