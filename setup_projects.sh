#!/bin/bash
# setup_projects.sh

ROOT="/Users/hectoraltamira/static-site-generator"
TARGET="/Users/hectoraltamira/Projects"

MODULES=("htmlnode.py" "parentnode.py" "textnode.py" "inline_markdown.py" 
         "block_to_block_type.py" "markdown_blocks.py" "extract_title.py" 
         "generate_page.py" "leafnode.py" "main.py" "extractmarkdown.py"
         "test_htmlnode.py" "test_parentnode.py" "test_textnode.py"
         "test_inline_markdown.py" "test_markdown_blocks.py"
         "test_block_to_block_type.py" "test_extractmarkdown.py")

echo "Creating 50 projects..."

for i in $(seq 1 50); do
    proj="Project_$i"
    dest="$TARGET/$proj"
    
    # Create directories
    mkdir -p "$dest/content" "$dest/src" "$dest/static" "$dest/public"
    
    # Copy SSG files
    cp *.html "$dest/" 2>/dev/null
    cp *.css "$dest/" 2>/dev/null
    cp *.png "$dest/static/images/" 2>/dev/null
    cp src/*.py "$dest/src/"
    cp static/* "$dest/static/" 2>/dev/null
    
    # Copy index.md to content
    cp content/index.md "$dest/content/" 2>/dev/null
    
    echo "Created: $proj"
done

echo "Done!"
