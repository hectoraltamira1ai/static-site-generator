import os
from markdown_blocks import markdown_to_html_node
from extract_title import extract_title

def generate_page(from_path, template_path, dest_path):
    print(f" * {from_path} {template_path} -> {dest_path}")

    # 1. Read the Markdown file and the Template file
    with open(from_path, 'r') as f:
        markdown_content = f.read()
    
    with open(template_path, 'r') as f:
        template_content = f.read()

    # 2. Convert Markdown to HTML string
    html_node = markdown_to_html_node(markdown_content)
    html_content = html_node.to_html()

    # 3. Extract the title
    title = extract_title(markdown_content)

    # 4. Replace placeholders in the template
    # Replaces {{ Title }} and {{ Content }}
    full_html = template_content.replace("{{ Title }}", title)
    full_html = full_html.replace("{{ Content }}", html_content)

    # 5. Write to the destination directory
    # Ensure the directory exists first
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    
    with open(dest_path, 'w') as f:
        f.write(full_html)
