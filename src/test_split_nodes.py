import unittest

from textnode import TextNode, TextType
from split_nodes import split_nodes_delimiter


class TestSplitNodes(unittest.TestCase):

    def test_split_bold(self):
        node = TextNode("Hello **world**!", TextType.TEXT)

        result = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        self.assertEqual(result, [
            TextNode("Hello ", TextType.TEXT),
            TextNode("world", TextType.BOLD),
            TextNode("!", TextType.TEXT),
        ])

    def test_split_italic(self):
        node = TextNode("Hello _world_!", TextType.TEXT)

        result = split_nodes_delimiter(
            [node], "_", TextType.ITALIC
        )

        self.assertEqual(result, [
            TextNode("Hello ", TextType.TEXT),
            TextNode("world", TextType.ITALIC),
            TextNode("!", TextType.TEXT),
        ])

    def test_split_code(self):
        node = TextNode("Use `print()` here", TextType.TEXT)

        result = split_nodes_delimiter(
            [node], "`", TextType.CODE
        )

        self.assertEqual(result, [
            TextNode("Use ", TextType.TEXT),
            TextNode("print()", TextType.CODE),
            TextNode(" here", TextType.TEXT),
        ])

    def test_preserve_non_text_nodes(self):
        node = TextNode("already bold", TextType.BOLD)

        result = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        self.assertEqual(result, [node])

    def test_missing_closing_delimiter(self):
        node = TextNode("Hello **world", TextType.TEXT)

        with self.assertRaises(ValueError):
            split_nodes_delimiter(
                [node], "**", TextType.BOLD
            )

    def test_multiple_delimiters(self):
        node = TextNode(
            "**Hello** and **World**",
            TextType.TEXT
        )

        result = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        self.assertEqual(result, [
            TextNode("Hello", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("World", TextType.BOLD),
        ])


if __name__ == "__main__":
    unittest.main()
