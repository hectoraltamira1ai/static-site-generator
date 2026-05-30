import unittest
from textnode import TextNode, TextType
from inline_markdown import (
    text_to_textnodes,
    split_nodes_delimiter,
    split_nodes_image,
    split_nodes_link,
    extract_markdown_images,
    extract_markdown_links,
)

class TestInlineMarkdown(unittest.TestCase):
    
    # ==========================================
    # 1. Tests for text_to_textnodes
    # ==========================================
    
    def test_text_to_textnodes_all_types(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        nodes = text_to_textnodes(text)
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
        self.assertEqual(nodes, expected)

    def test_text_to_textnodes_plain_text(self):
        text = "Just some plain old markdown text without styling."
        nodes = text_to_textnodes(text)
        expected = [TextNode("Just some plain old markdown text without styling.", TextType.TEXT)]
        self.assertEqual(nodes, expected)

    def test_text_to_textnodes_consecutive_styles(self):
        text = "**Bold**_Italic_`code`"
        nodes = text_to_textnodes(text)
        expected = [
            TextNode("Bold", TextType.BOLD),
            TextNode("Italic", TextType.ITALIC),
            TextNode("code", TextType.CODE),
        ]
        self.assertEqual(nodes, expected)

    # ==========================================
    # 2. Tests for split_nodes_delimiter
    # ==========================================

    def test_split_delimiter_bold(self):
        node = TextNode("This is **bold** text", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, expected)

    def test_split_delimiter_missing_closing(self):
        node = TextNode("This is **invalid bold text", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "**", TextType.BOLD)

    # ==========================================
    # 3. Tests for extract functions
    # ==========================================

    def test_extract_markdown_images(self):
        text = "This is an ![image](https://i.imgur.com/z3c0gq5.png) and ![another](https://i.imgur.com/a.png)"
        matches = extract_markdown_images(text)
        self.assertEqual(matches, [("image", "https://i.imgur.com/z3c0gq5.png"), ("another", "https://i.imgur.com/a.png")])

    def test_extract_markdown_links(self):
        text = "This is a [link](https://www.example.com) and [another](https://www.example.org)"
        matches = extract_markdown_links(text)
        self.assertEqual(matches, [("link", "https://www.example.com"), ("another", "https://www.example.org")])

    # ==========================================
    # 4. Tests for split asset nodes
    # ==========================================

    def test_split_nodes_image(self):
        node = TextNode("This is an ![image](https://example.com/img.png) node", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        expected = [
            TextNode("This is an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://example.com/img.png"),
            TextNode(" node", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, expected)

    def test_split_nodes_link(self):
        node = TextNode("Check out [Boot.dev](https://boot.dev) for learning!", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        expected = [
            TextNode("Check out ", TextType.TEXT),
            TextNode("Boot.dev", TextType.LINK, "https://boot.dev"),
            TextNode(" for learning!", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, expected)


if __name__ == "__main__":
    unittest.main()
