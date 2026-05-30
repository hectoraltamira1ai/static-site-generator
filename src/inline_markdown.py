import re
from src.textnode import TextNode, TextType

def text_to_textnodes(text):
    """
    Converts a raw string of markdown text into a list of TextNode objects
    by sequentially applying all splitting parsing functions.
    """
    nodes = [TextNode(text, TextType.TEXT)]
    
    # 1. Split by delimiters
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    
    # 2. Split by markdown assets
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    
    return nodes


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    """
    Splits a list of TextNodes on a specific string delimiter.
    """
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        
        split_nodes = []
        sections = old_node.text.split(delimiter)
        if len(sections) % 2 == 0:
            raise ValueError(f"Invalid markdown syntax: matching delimiter '{delimiter}' not found.")
            
        for i in range(len(sections)):
            if sections[i] == "":
                continue
            if i % 2 == 0:
                split_nodes.append(TextNode(sections[i], TextType.TEXT))
            else:
                split_nodes.append(TextNode(sections[i], text_type))
        new_nodes.extend(split_nodes)
    return new_nodes


def split_nodes_image(old_nodes):
    """
    Extracts inline markdown images out of TextNodes.
    """
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        
        current_text = old_node.text
        images = extract_markdown_images(current_text)
        
        if len(images) == 0:
            new_nodes.append(old_node)
            continue
            
        for image_alt, image_link in images:
            sections = current_text.split(f"![{image_alt}]({image_link})", 1)
            if len(sections) != 2:
                continue
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(image_alt, TextType.IMAGE, image_link))
            current_text = sections[1]
            
        if current_text != "":
            new_nodes.append(TextNode(current_text, TextType.TEXT))
            
    return new_nodes


def split_nodes_link(old_nodes):
    """
    Extracts inline markdown links out of TextNodes.
    """
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
            
        current_text = old_node.text
        links = extract_markdown_links(current_text)
        
        if len(links) == 0:
            new_nodes.append(old_node)
            continue
            
        for link_text, link_url in links:
            sections = current_text.split(f"[{link_text}]({link_url})", 1)
            if len(sections) != 2:
                continue
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(link_text, TextType.LINK, link_url))
            current_text = sections[1]
            
        if current_text != "":
            new_nodes.append(TextNode(current_text, TextType.TEXT))
            
    return new_nodes


def extract_markdown_images(text):
    """
    Uses regex to extract image alt texts and URLs into a list of tuples.
    """
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)


def extract_markdown_links(text):
    """
    Uses regex to extract hyperlink texts and URLs into a list of tuples.
    """
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)
