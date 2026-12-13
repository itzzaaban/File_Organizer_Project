# File Organizer — Operating Systems Project

A Python desktop utility that sorts files in one user-selected folder by file extension.

## Requirements
- Windows 10/11 or Linux
- Python 3.9 or later
- Tkinter (included with most standard Python installations)

## Run
```bash
python file_organizer.py
```

## How to use
1. Click **Choose Folder** and select a test folder.
2. Click **Preview Files** to see the file names, extensions, and target categories. Preview does not move anything.
3. Click **Organize Files** and confirm.
4. Review the summary and the newly created category folders.

## Categories
Documents, Images, Videos, Audio, Spreadsheets, Archives, and Others.

## Safety
- The app only processes regular files directly inside the selected folder; it does not recursively scan subfolders.
- It asks for confirmation before moving files.
- It never intentionally overwrites an existing destination file; a numbered suffix is added to duplicate names.
- It does not delete files or upload data to the internet.

## Team
- Mahrosh Anwar — EB2521016072
- Anas — EB2521016057
- Aabaan — EB2521016001
- Umer — EB2521016093

Course: Operating Systems | Submitted to: Miss Nazish Imran
