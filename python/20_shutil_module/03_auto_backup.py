import os
import shutil
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

source_folder = r"E:\programming\DSA"
backup_folder = r"E:\programming\backup"

# Ensure backup folder exists
os.makedirs(backup_folder, exist_ok=True)

class BackupHandler(FileSystemEventHandler):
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
        if not os.path.isfile(src_path):
            return
        file_name = os.path.basename(src_path)
        dst_path = os.path.join(backup_folder, file_name)
        try:
            shutil.copy2(src_path, dst_path)
            print(f"Backed up: {file_name}")
        except Exception as e:
            print(f"Error backing up {file_name}: {e}")

    def delete_backup(self, src_path):
        file_name = os.path.basename(src_path)
        backup_path = os.path.join(backup_folder, file_name)
        if os.path.exists(backup_path):
            try:
                os.remove(backup_path)
                print(f"Deleted from backup: {file_name}")
            except Exception as e:
                print(f"Error deleting {file_name} from backup: {e}")
        else:
            print(f"File deleted from source, but not found in backup: {file_name}")

def main():
    print(f"Monitoring: {source_folder}")
    
    # Initial backup of existing files
    for file in os.listdir(source_folder):
        full_path = os.path.join(source_folder, file)
        if os.path.isfile(full_path):
            shutil.copy2(full_path, os.path.join(backup_folder, file))
            print(f"Initial backup: {file}")
    
    event_handler = BackupHandler()
    observer = Observer()
    observer.schedule(event_handler, path=source_folder, recursive=False)
    observer.start()
    print("Started monitoring... Press Ctrl+C to stop.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    main()
