'''
introduction about file backup tool  using python
takes files from the source folder
copies them into a backup folder
preserves  data in case of accidental deletion corruption or system failures

os module -> files and directory handling
shutil ->  copying files
datetime -> timestamp backups
try - except -> error handling
'''
import os
import shutil
from datetime import datetime
def backup_files(source_dir ,backup_dir):
    try:
        if not os.path.exists(source_dir):
            raise FileNotFoundError("Source folder does not exist")
        #create back up folder with timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        back_up_path = os.path.join(backup_dir,f"backup_{timestamp}")
        os.makedirs(back_up_path)

        for file in  os.listdir(source_dir):
            src_path = os.path.join(source_dir, file)
            if os.path.isfile(src_path):
                shutil.copy2(src_path, back_up_path)
        print("Backup completed")
        
    except FileNotFoundError as e:
        print(e)
    except PermissionError as e:
        print(e,"permission denied")
    except Exception as e:
        print(e)


source = "/sourcefolder"
backup = "/backupfolder"
backup_files(source,backup)
