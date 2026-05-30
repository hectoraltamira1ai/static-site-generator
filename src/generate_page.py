import os


from src.markdown_blocks import markdown_to_html_node
from src.extract_title import extract_title

def generate_page(from_path, template_path, dest_path, basepath):
    print(f" * Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, 'r') as f:
        markdown = f.read()
    with open(template_path, 'r') as f:
        template = f.read()

    html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)

    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", html)

    # Perform the basepath replacements
    template = template.replace('href="/', f'href="{basepath}')
    template = template.replace('src="/', f'src="{basepath}')

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, "w") as f:
        f.write(template)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    # Crawl every entry in the content directory
    for filename in os.listdir(dir_path_content):
        from_path = os.path.join(dir_path_content, filename)
        dest_path = os.path.join(dest_dir_path, filename)

        if os.path.isfile(from_path):
            # Only process markdown files
            if from_path.endswith(".md"):
                # Change extension from .md to .html
                final_dest_path = dest_path.replace(".md", ".html")
                # Pass basepath here
                generate_page(from_path, template_path, final_dest_path, basepath)
        else:
            # If it's a directory, ensure the destination directory exists
            os.makedirs(dest_path, exist_ok=True)
            # Recurse and pass basepath
            generate_pages_recursive(from_path, template_path, dest_path, basepath)
