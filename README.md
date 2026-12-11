# Folder Cleaner

A small Windows tool that picks a folder and renames **every subfolder inside it, at all levels**, by removing any text in parentheses `( )`.

**Example**

| Before | After |
|---|---|
| `25nov (final)` | `25nov` |
| `Project Alpha (old) (v2)` | `Project Alpha` |
| `BLR (backup)/November (edited)/25nov (raw)` | `BLR/November/25nov` |

## Download

**[⬇ Download the latest FolderCleaner.exe](https://github.com/Crusaderkr/Remove-parenthesis-from-folders/releases/tag/FolderCleanerV1)**

No installation and no Python needed. Just download and double-click.

> **Windows SmartScreen warning?** Because the app is not code-signed, Windows may show "Windows protected your PC". Click **More info → Run anyway**. The full source code is in this repository so you can check exactly what it does, or build it yourself (see below).

## How to use

1. Run `FolderCleaner.exe`.
2. Select the top-level folder you want to clean.


  <img width="728" height="491" alt="image" src="https://github.com/user-attachments/assets/ae231dae-c9fb-4686-9a42-b8f0f908feee" /> <br> 
3. Confirm the prompt.


  <img width="533" height="268" alt="image" src="https://github.com/user-attachments/assets/bc1d4883-d949-4c2c-9af9-19dd5d584216" />  <br>

  
4. A summary shows how many folders were renamed, skipped, or failed.

 
<img width="182" height="185" alt="image" src="https://github.com/user-attachments/assets/8b7dc853-f97c-46bc-b0a8-09e6c5ed5226" />  <br>
 

## Behaviour

- Works through the **entire folder tree** starting from the selected folder.
- The folder you select is **not** renamed, only what is inside it.
- Deepest folders are processed first, so renaming a parent never breaks a child's path.
- Extra spaces left behind are cleaned up.
- If the cleaned name would be **empty**, or a folder with that name **already exists**, the folder is skipped (nothing is overwritten).
- Only folders are renamed. Files are never touched.

> ⚠️ **There is no undo.** Renames are applied directly. Make a backup or test on a copy of your data first.

## Run from source

Requires Python 3.8+ (uses only the standard library: `os`, `re`, `tkinter`).

```bash
python main.py
```

## Build the .exe yourself

```bash
pip install pyinstaller
python -m PyInstaller --onefile --name FolderCleaner main.py
```

The executable is created at `dist/FolderCleaner.exe`.

## Requirements for the .exe

- Windows 10 or 11 (64-bit)
- Nothing else. Python is bundled inside the file.

## License

MIT. See [LICENSE](LICENSE).
=======
# Remove-parenthesis-from-folders
A .exe and .py file to remove parenthesis from folder names recessively from the selected folder, you can directly use the executable if your are on windows, for Mac and Linux you can create your own executable.
>>>>>>> 8cea82813adc621bdaf516f461278db3ef6839ea
