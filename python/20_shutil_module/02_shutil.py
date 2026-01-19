#Organize Files by type (file manager)

import shutil
from pathlib import Path
import os

download_folder=str(Path.home()/"Downloads")

file_types={
    'Images':['.jpg','jpeg','.png'],
    'PDFs':['.pdf'],
    'Docs':['.docx','.doc','.txt'],
}

#organize files based on their extensions

for file_name in os.listdir(download_folder):
    file_path=os.path.join(download_folder,file_name)
    if os.path.isfile(file_path):
        for folder,extensions in file_types.items():
            if any(file_name.endswith(ext) for ext in extensions):
                target_folder = os.path.join(download_folder, folder)
                os.makedirs(target_folder, exist_ok=True)
                shutil.move(file_path, target_folder)
                print(f"Moved: {file_name} -> {folder}")


 