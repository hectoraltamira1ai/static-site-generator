import unittest
from htmlnode import HTMLNode, LeafNode

class TestHTMLNode(unittest.TestCase):
    def test_to_html_props(self):
        node = HTMLNode("div", "Hello", None, {"class": "greeting", "id": "main"})
        self.assertEqual(node.props_to_html(), ' class="greeting" id="main"')

    def test_values(self):
        node = HTMLNode("p", "test value")
        self.assertEqual(node.tag, "p")
        self.assertEqual(node.value, "test value")

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com">Click me!</a>',
        )

    def test_leaf_to_html_raw(self):
        node = LeafNode(None, "Just raw text here")
        self.assertEqual(node.to_html(), "Just raw text here")

    def test_leaf_repr(self):
        node = LeafNode("b", "Bold text")
        self.assertEqual(repr(node), "LeafNode(b, Bold text, None)")

if __name__ == "__main__":
    unittest.main()
