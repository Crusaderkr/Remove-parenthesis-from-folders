import os
import re
import tkinter as tk
from tkinter import filedialog, messagebox


def clean_folder_name(name):
    """Remove (...) and their contents from a folder name."""
    cleaned = re.sub(r"\s*\(.*?\)", "", name)
    cleaned = " ".join(cleaned.split())
    return cleaned.strip()


def rename_tree(root_folder):
    renamed, skipped, failed = 0, 0, 0

    # topdown=False -> deepest folders first, so renaming a parent
    # never invalidates paths of folders still waiting to be processed
    for current_dir, subdirs, _files in os.walk(root_folder, topdown=False):
        for name in subdirs:
            old_path = os.path.join(current_dir, name)
            new_name = clean_folder_name(name)

            if not new_name or new_name == name:
                skipped += 1
                continue

            new_path = os.path.join(current_dir, new_name)

            if os.path.exists(new_path):
                print(f"SKIP (target exists): {old_path}  ->  {new_name}")
                skipped += 1
                continue

            try:
                os.rename(old_path, new_path)
                print(f"RENAMED: {old_path}\n     ->  {new_name}\n")
                renamed += 1
            except Exception as e:
                print(f"FAILED:  {old_path}  ({e})")
                failed += 1

    return renamed, skipped, failed


# ================= MAIN =================
root = tk.Tk()
root.withdraw()
root.lift()
root.attributes("-topmost", True)
root.after_idle(root.attributes, "-topmost", False)
root.update()

folder = filedialog.askdirectory(title="Select Parent Folder", parent=root)

if not folder:
    messagebox.showwarning("Cancelled", "No folder selected.")
else:
    if messagebox.askyesno(
        "Confirm",
        f"Rename ALL subfolders (every level) inside:\n\n{folder}\n\n"
        "Anything in ( ) will be removed from folder names. Continue?",
    ):
        r, s, f = rename_tree(folder)
        summary = f"Renamed: {r}\nSkipped: {s}\nFailed: {f}"
        print("\n" + "=" * 40 + "\n" + summary)
        messagebox.showinfo("Done", summary)

root.destroy()