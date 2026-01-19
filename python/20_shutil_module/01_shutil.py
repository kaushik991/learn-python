import shutil
import os
source_folder='DSA'
backup_folder='backup'

#ceate the backup folder if it doesn't exist
os.makedirs(backup_folder,exist_ok=True)

#copy all .txt files to the backup folder
for file_name in os.listdir(source_folder):
    if file_name.endswith('.txt'):
        full_file_path=os.path.join(source_folder,file_name)
        shutil.copy(full_file_path,backup_folder)
        print(f'Backed up:{file_name}')
