import os
import shutil

def copy_files_recursive(source_dir_path, dest_dir_path):
    # 1. Create destination directory if it doesn't exist
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)
    
    # 2. Iterate through all items in the source directory
    for filename in os.listdir(source_dir_path):
        from_path = os.path.join(source_dir_path, filename)
        to_path = os.path.join(dest_dir_path, filename)
        
        # 3. If it's a file, copy it; if a directory, recurse
        if os.path.isfile(from_path):
            print(f" * {from_path} -> {to_path}")
            shutil.copy(from_path, to_path)
        else:
            copy_files_recursive(from_path, to_path)
