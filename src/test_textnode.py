
import unittest
from textnode import TextNode, TextType, text_node_to_html_node

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("Hello", TextType.BOLD)
        node2 = TextNode("Hello", TextType.BOLD)

        self.assertEqual(node, node2)

    def test_different_text(self):
        node = TextNode("Hello", TextType.BOLD)
        node2 = TextNode("World", TextType.BOLD)

        self.assertNotEqual(node, node2)

    def test_different_text_type(self):
        node = TextNode("Hello", TextType.BOLD)
        node2 = TextNode("Hello", TextType.ITALIC)

        self.assertNotEqual(node, node2)

    def test_different_url(self):
        node = TextNode(
            "Boot.dev",
            TextType.LINK,
            "https://www.boot.dev"
        )
        node2 = TextNode(
            "Boot.dev",
            TextType.LINK,
            "https://google.com"
        )

        self.assertNotEqual(node, node2)

    def test_none_url(self):
        node = TextNode("Hello", TextType.TEXT)
        node2 = TextNode("Hello", TextType.TEXT, None)

        self.assertEqual(node, node2)


    def test_text_node_to_html_text(self):
        node = TextNode("Hello", TextType.TEXT)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "Hello")

    def test_text_node_to_html_bold(self):
        node = TextNode("Bold text", TextType.BOLD)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "Bold text")

    def test_text_node_to_html_italic(self):
        node = TextNode("Italic text", TextType.ITALIC)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "Italic text")

    def test_text_node_to_html_code(self):
        node = TextNode("print('Hello')", TextType.CODE)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "print('Hello')")

    def test_text_node_to_html_link(self):
        node = TextNode(
            "Google",
            TextType.LINK,
            "https://google.com"
        )
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Google")
        self.assertEqual(
            html_node.props,
            {"href": "https://google.com"}
        )

    def test_text_node_to_html_image(self):
        node = TextNode(
            "A cute cat",
            TextType.IMAGE,
            "cat.png"
        )
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(
            html_node.props,
            {
                "src": "cat.png",
                "alt": "A cute cat"
            }
        )

    def test_text_node_to_html_invalid_type(self):
        node = TextNode("Hello", "invalid")

        with self.assertRaises(ValueError):
            text_node_to_html_node(node)



if __name__ == "__main__":
    unittest.main()
