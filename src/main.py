import sys
import os
import shutil

# These imports work correctly when running 'python3 -m src.main' from the root
from src.copy_static import copy_files_recursive
from src.generate_page import generate_pages_recursive

def main():
    # 1. Handle basepath from CLI argument, default to "/"
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    # 2. Set directories (build to 'docs' instead of 'public')
    dir_path_static = "./static"
    dir_path_docs = "./docs"
    dir_path_content = "./content"
    template_path = "template.html"

    print("Deleting docs directory...")
    if os.path.exists(dir_path_docs):
        shutil.rmtree(dir_path_docs)

    print("Copying static files to docs directory...")
    copy_files_recursive(dir_path_static, dir_path_docs)

    print("Generating pages...")
    # 3. Pass basepath to the generator
    generate_pages_recursive(dir_path_content, template_path, dir_path_docs, basepath)

if __name__ == "__main__":
    main()
