import unittest
from block_to_block_type import BlockType, block_to_block_type

class TestBlockToBlockType(unittest.TestCase):
    def test_paragraph(self):
        block = "This is a normal paragraph with standard text.\nIt spans multiple lines."
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_heading(self):
        self.assertEqual(block_to_block_type("# Heading 1"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("### Heading 3"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("###### Heading 6"), BlockType.HEADING)
        # Missing space means it's a paragraph, not a heading
        self.assertEqual(block_to_block_type("#######Too many hash symbols"), BlockType.PARAGRAPH)

    def test_code_block(self):
        block = "```\nprint('hello world')\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_quote_block(self):
        block1 = ">This is a quote\n>It has multiple lines"
        block2 = "> This is a quote with spaces\n>  It also has multiple lines"
        self.assertEqual(block_to_block_type(block1), BlockType.QUOTE)
        self.assertEqual(block_to_block_type(block2), BlockType.QUOTE)

    def test_unordered_list(self):
        block = "- Item 1\n- Item 2\n- Item 3"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)
        
        # Fails condition if missing a space after the dash
        bad_block = "-Item 1\n-Item 2"
        self.assertEqual(block_to_block_type(bad_block), BlockType.PARAGRAPH)

    def test_ordered_list(self):
        block = "1. First item\n2. Second item\n3. Third item"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)
        
        # Fails condition if it doesn't start with 1
        bad_start_block = "2. Second item\n3. Third item"
        self.assertEqual(block_to_block_type(bad_start_block), BlockType.PARAGRAPH)
        
        # Fails condition if not incrementing properly
        bad_increment_block = "1. First item\n3. Third item"
        self.assertEqual(block_to_block_type(bad_increment_block), BlockType.PARAGRAPH)

if __name__ == "__main__":
    unittest.main()
