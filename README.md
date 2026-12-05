# File Sorter

A Python desktop utility with a graphical interface (`tkinter`) to organize files inside a selected directory into categorized folders based on file extensions.

## Version 1.0 (Current Features)

- **Directory selection via GUI:** Choose any target folder using a native folder picker dialog.
- **Automatic subfolder creation:** Creates destination folders if they do not already exist (`Pdf files`, `images`, `Hojas de calculo`, and a fallback `otros` folder).
- **Extension-based file sorting:** Scans files in the selected directory (ignoring subdirectories), matches file extensions case-insensitively, and moves matching files into their corresponding folders.
- **Status feedback:** Displays confirmation in the interface once files in the selected directory have been processed.

## Project Structure

- `main.py`: Application entry point that launches the graphical interface.
- `GUI.py`: Builds the `tkinter` window, buttons, labels, and connects UI actions to the sorting logic.
- `FileSorter.py`: Contains the core logic for listing files, creating target folders, and moving files.

## Future Improvements (Roadmap)

- **Custom categories and extensions:** Allow users to add, edit, or remove custom destination folders and their associated file extensions directly from the app or a configuration file.
- **Duplicate / name collision handling:** Prevent silent overwrites or move errors when a file with the same name already exists in the destination folder (e.g., renaming, skipping, or prompting the user).
- **Error handling and validation:** Add `try/except` blocks and clear UI error messages for locked/in-use files, permission issues, or invalid paths.
- **UI & UX polish:** Improve layout spacing, responsiveness, visual styling, and progress/summary feedback (such as counts of moved files per category).
- **Code refactoring & configuration:** Decouple UI initialization from module-level execution in `GUI.py` and avoid relying on a global `carpetas` dictionary in `FileSorter.py`.