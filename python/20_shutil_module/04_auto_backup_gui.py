import os
import shutil
import threading
import time
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class BackupHandler(FileSystemEventHandler):
    def __init__(self, source, backup, log_func):
        self.source = source
        self.backup = backup
        self.log = log_func

    def on_created(self, event):
        if not event.is_directory:
            self.backup_file(event.src_path)

    def on_modified(self, event):
        if not event.is_directory:
            self.backup_file(event.src_path)

    def on_deleted(self, event):
        if not event.is_directory:
            self.delete_backup(event.src_path)

    def backup_file(self, src_path):
        file_name = os.path.basename(src_path)
        dst_path = os.path.join(self.backup, file_name)
        try:
            shutil.copy2(src_path, dst_path)
            self.log(f"Backed up: {file_name}")
        except Exception as e:
            self.log(f"Error backing up {file_name}: {e}")

    def delete_backup(self, src_path):
        file_name = os.path.basename(src_path)
        dst_path = os.path.join(self.backup, file_name)
        if os.path.exists(dst_path):
            try:
                os.remove(dst_path)
                self.log(f"Deleted from backup: {file_name}")
            except Exception as e:
                self.log(f"Error deleting {file_name}: {e}")

class BackupApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Auto Backup App")

        self.source_folder = tk.StringVar()
        self.backup_folder = tk.StringVar()

        self.setup_ui()

    def setup_ui(self):
        tk.Label(self.root, text="Source Folder:").pack()
        tk.Entry(self.root, textvariable=self.source_folder, width=50).pack()
        tk.Button(self.root, text="Browse", command=self.browse_source).pack()

        tk.Label(self.root, text="Backup Folder:").pack()
        tk.Entry(self.root, textvariable=self.backup_folder, width=50).pack()
        tk.Button(self.root, text="Browse", command=self.browse_backup).pack()

        tk.Button(self.root, text="Start Backup", command=self.start_backup).pack(pady=10)

        self.output = scrolledtext.ScrolledText(self.root, width=60, height=15)
        self.output.pack()

    def browse_source(self):
        folder = filedialog.askdirectory()
        if folder:
            self.source_folder.set(folder)

    def browse_backup(self):
        folder = filedialog.askdirectory()
        if folder:
            self.backup_folder.set(folder)

    def log(self, message):
        self.output.insert(tk.END, message + '\n')
        self.output.see(tk.END)

    def start_backup(self):
        src = self.source_folder.get()
        bkp = self.backup_folder.get()

        if not os.path.isdir(src) or not os.path.isdir(bkp):
            messagebox.showerror("Error", "Please select valid source and backup folders.")
            return

        self.log("Starting initial backup...")
        for file in os.listdir(src):
            full_path = os.path.join(src, file)
            if os.path.isfile(full_path):
                shutil.copy2(full_path, os.path.join(bkp, file))
                self.log(f"Initial backup: {file}")

        handler = BackupHandler(src, bkp, self.log)
        observer = Observer()
        observer.schedule(handler, path=src, recursive=False)
        observer_thread = threading.Thread(target=observer.start, daemon=True)
        observer_thread.start()
        self.log("Monitoring started. Leave this window open.")

if __name__ == "__main__":
    root = tk.Tk()
    app = BackupApp(root)
    root.mainloop()
