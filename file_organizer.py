import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
from datetime import datetime

CATEGORIES = {
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx"},
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi"},
    "Audio": {".mp3", ".wav", ".aac", ".flac"},
    "Spreadsheets": {".xlsx", ".xls", ".csv"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
}

def category_for(path: Path) -> str:
    extension = path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"

def unique_destination(destination: Path) -> Path:
    """Return a destination path that will not overwrite an existing file."""
    if not destination.exists():
        return destination
    stem, suffix = destination.stem, destination.suffix
    counter = 1
    while True:
        candidate = destination.with_name(f"{stem}_{counter}{suffix}")
        if not candidate.exists():
            return candidate
        counter += 1

class FileOrganizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("File Organizer | Operating Systems Project")
        self.root.geometry("850x590")
        self.root.minsize(720, 500)
        self.folder = None

        title = tk.Label(root, text="FILE ORGANIZER", font=("Arial", 22, "bold"), fg="#12345a")
        title.pack(pady=(16, 2))
        tk.Label(root, text="Automatically sort files into category folders",
                 font=("Arial", 10)).pack(pady=(0, 14))

        top = tk.Frame(root)
        top.pack(fill="x", padx=18)
        self.path_var = tk.StringVar(value="No folder selected")
        tk.Entry(top, textvariable=self.path_var, state="readonly").pack(
            side="left", fill="x", expand=True, ipady=6)
        tk.Button(top, text="Choose Folder", command=self.choose_folder,
                  bg="#174a78", fg="white", padx=12).pack(side="left", padx=(8, 0))

        columns = ("filename", "type", "category")
        self.table = ttk.Treeview(root, columns=columns, show="headings", height=15)
        self.table.heading("filename", text="File Name")
        self.table.heading("type", text="Extension")
        self.table.heading("category", text="Destination Category")
        self.table.column("filename", width=390)
        self.table.column("type", width=100, anchor="center")
        self.table.column("category", width=220, anchor="center")
        self.table.pack(fill="both", expand=True, padx=18, pady=14)

        buttons = tk.Frame(root)
        buttons.pack(pady=4)
        tk.Button(buttons, text="Preview Files", command=self.preview,
                  padx=18, pady=8).pack(side="left", padx=6)
        tk.Button(buttons, text="Organize Files", command=self.organize,
                  bg="#16804a", fg="white", padx=18, pady=8).pack(side="left", padx=6)
        tk.Button(buttons, text="Clear", command=self.clear,
                  padx=18, pady=8).pack(side="left", padx=6)

        self.status = tk.StringVar(value="Select a folder, then preview its files.")
        tk.Label(root, textvariable=self.status, anchor="w", relief="sunken").pack(
            fill="x", side="bottom", padx=10, pady=10)

    def choose_folder(self):
        selected = filedialog.askdirectory(title="Select a folder to organize")
        if selected:
            self.folder = Path(selected)
            self.path_var.set(str(self.folder))
            self.preview()

    def clear(self):
        for item in self.table.get_children():
            self.table.delete(item)
        self.status.set("List cleared.")

    def preview(self):
        if not self.folder or not self.folder.is_dir():
            messagebox.showwarning("Folder required", "Please choose a valid folder first.")
            return
        self.clear()
        files = [p for p in self.folder.iterdir() if p.is_file()]
        for path in sorted(files, key=lambda p: p.name.lower()):
            self.table.insert("", "end", values=(path.name, path.suffix or "(no extension)",
                                                  category_for(path)))
        self.status.set(f"Preview: {len(files)} file(s) found. No files have been moved.")

    def organize(self):
        if not self.folder or not self.folder.is_dir():
            messagebox.showwarning("Folder required", "Please choose a valid folder first.")
            return
        if not messagebox.askyesno(
            "Confirm organization",
            "Files in the selected folder will be moved into category subfolders. Continue?"
        ):
            return

        moved = skipped = errors = 0
        error_messages = []
        try:
            files = [p for p in self.folder.iterdir() if p.is_file()]
            for source in files:
                category = category_for(source)
                destination_folder = self.folder / category
                try:
                    destination_folder.mkdir(exist_ok=True)
                    destination = unique_destination(destination_folder / source.name)
                    shutil.move(str(source), str(destination))
                    moved += 1
                except (OSError, shutil.Error) as exc:
                    errors += 1
                    error_messages.append(f"{source.name}: {exc}")
        except OSError as exc:
            messagebox.showerror("Folder error", str(exc))
            return

        self.preview()
        summary = (f"Organization completed.\n\nMoved: {moved}\n"
                   f"Skipped: {skipped}\nErrors: {errors}")
        if error_messages:
            summary += "\n\nFirst error:\n" + error_messages[0]
        self.status.set(f"Completed at {datetime.now().strftime('%H:%M:%S')} | "
                        f"Moved: {moved} | Errors: {errors}")
        messagebox.showinfo("Organization Summary", summary)

if __name__ == "__main__":
    root = tk.Tk()
    app = FileOrganizerApp(root)
    root.mainloop()
