import unittest
# ADD THIS IMPORT STATEMENT:
from extractmarkdown import extract_markdown_images, extract_markdown_links

class TestMarkdownExtractors(unittest.TestCase):

    def test_extract_markdown_images(self):
        # Test case from assignment
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

        # Test case with multiple images
        text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        matches_multiple = extract_markdown_images(text)
        self.assertListEqual([
            ("rick roll", "https://i.imgur.com/aKaOqIh.gif"),
            ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")
        ], matches_multiple)

    def test_extract_markdown_links(self):
        # Test case from assignment
        text = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        matches = extract_markdown_links(text)
        self.assertListEqual([
            ("to boot dev", "https://www.boot.dev"),
            ("to youtube", "https://www.youtube.com/@bootdotdev")
        ], matches)

    def test_links_do_not_extract_images(self):
        # Ensure image patterns are not mixed up or extracted by extract_markdown_links
        text = "This contains a link [Google](https://google.com) and an image ![logo](https://google.com/logo.png)"
        link_matches = extract_markdown_links(text)
        image_matches = extract_markdown_images(text)

        self.assertListEqual([("Google", "https://google.com")], link_matches)
        self.assertListEqual([("logo", "https://google.com/logo.png")], image_matches)

if __name__ == "__main__":
    unittest.main()
