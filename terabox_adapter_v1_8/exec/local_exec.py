import os
import shutil

def copy_to_local(source_path, target_path):
    os.makedirs(os.path.dirname(target_path), exist_ok=True)
    shutil.copy2(source_path, target_path)
