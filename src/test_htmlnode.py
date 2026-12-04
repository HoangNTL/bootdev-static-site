

import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html_with_multiple_props(self):
        node = HTMLNode(
            tag="a",
            props={
                "href": "https://google.com",
                "target": "_blank"
            }
        )

        expected = ' href="https://google.com" target="_blank"'
        self.assertEqual(node.props_to_html(), expected)

    def test_props_to_html_with_no_props(self):
        node = HTMLNode(tag="p")

        self.assertEqual(node.props_to_html(), "")

    def test_props_to_html_with_empty_props(self):
        node = HTMLNode(tag="p", props={})

        self.assertEqual(node.props_to_html(), "")

    def test_props_to_html_with_one_prop(self):
        node = HTMLNode(
            tag="img",
            props={"src": "image.png"}
        )

        self.assertEqual(
            node.props_to_html(),
            ' src="image.png"'
        )


if __name__ == "__main__":
    unittest.main()
