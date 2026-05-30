import os
import shutil
from generate_page import generate_page

def copy_files_recursive(source_dir_path, dest_dir_path):
    # Create the destination directory if it doesn't exist
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)

    # Iterate through all items in the source directory
    for filename in os.listdir(source_dir_path):
        from_path = os.path.join(source_dir_path, filename)
        to_path = os.path.join(dest_dir_path, filename)

        print(f" * {from_path} -> {to_path}")

        if os.path.isfile(from_path):
            shutil.copy(from_path, to_path)
        else:
            copy_files_recursive(from_path, to_path)

def main():
    # 1. Clean the public directory
    print("Deleting public directory...")
    if os.path.exists("public"):
        shutil.rmtree("public")

    # 2. Copy static files
    print("Copying static files to public directory...")
    copy_files_recursive("static", "public")

    # 3. Generate the index page
    print("Generating page...")
    generate_page(
        "content/index.md", 
        "template.html", 
        "public/index.html"
    )

if __name__ == "__main__":
    main()
