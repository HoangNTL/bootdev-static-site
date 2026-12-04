
import unittest

from inline_markdown import (
    extract_markdown_images,
    extract_markdown_links,
    split_nodes_image,
    split_nodes_link,
    text_to_textnodes,
)
from textnode import TextNode, TextType

class TestExtractMarkdown(unittest.TestCase):

    def test_extract_markdown_images(self):
        text = (
            "This is text with an "
            "![image](https://i.imgur.com/zjjcJKZ.png)"
        )

        matches = extract_markdown_images(text)

        self.assertEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")],
            matches
        )

    def test_extract_multiple_images(self):
        text = (
            "![rick roll](https://example.com/rick.gif) "
            "![obi wan](https://example.com/obi.jpeg)"
        )

        matches = extract_markdown_images(text)

        self.assertEqual(
            [
                ("rick roll", "https://example.com/rick.gif"),
                ("obi wan", "https://example.com/obi.jpeg"),
            ],
            matches
        )

    def test_extract_markdown_links(self):
        text = (
            "This is text with a link "
            "[to boot dev](https://www.boot.dev)"
        )

        matches = extract_markdown_links(text)

        self.assertEqual(
            [("to boot dev", "https://www.boot.dev")],
            matches
        )

    def test_extract_multiple_links(self):
        text = (
            "[Google](https://google.com) "
            "[YouTube](https://youtube.com)"
        )

        matches = extract_markdown_links(text)

        self.assertEqual(
            [
                ("Google", "https://google.com"),
                ("YouTube", "https://youtube.com"),
            ],
            matches
        )

    def test_links_should_not_match_images(self):
        text = "![cat](cat.png)"

        matches = extract_markdown_links(text)

        self.assertEqual([], matches)

    def test_images_should_not_match_links(self):
        text = "[Google](google.com)"

        matches = extract_markdown_images(text)

        self.assertEqual([], matches)

    def test_no_markdown(self):
        text = "Hello world"

        self.assertEqual([], extract_markdown_images(text))
        self.assertEqual([], extract_markdown_links(text))

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
            " and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )

        result = split_nodes_image([node])

        self.assertEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode(
                    "image",
                    TextType.IMAGE,
                    "https://i.imgur.com/zjjcJKZ.png",
                ),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image",
                    TextType.IMAGE,
                    "https://i.imgur.com/3elNhQu.png",
                ),
            ],
            result,
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev)"
            " and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )

        result = split_nodes_link([node])

        self.assertEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode(
                    "to boot dev",
                    TextType.LINK,
                    "https://www.boot.dev",
                ),
                TextNode(" and ", TextType.TEXT),
                TextNode(
                    "to youtube",
                    TextType.LINK,
                    "https://www.youtube.com/@bootdotdev",
                ),
            ],
            result,
        )

    def test_split_image_at_beginning(self):
        node = TextNode("![cat](cat.png) is cute", TextType.TEXT)

        result = split_nodes_image([node])

        self.assertEqual(
            [
                TextNode("cat", TextType.IMAGE, "cat.png"),
                TextNode(" is cute", TextType.TEXT),
            ],
            result,
        )

    def test_split_image_at_end(self):
        node = TextNode("Look at this ![cat](cat.png)", TextType.TEXT)

        result = split_nodes_image([node])

        self.assertEqual(
            [
                TextNode("Look at this ", TextType.TEXT),
                TextNode("cat", TextType.IMAGE, "cat.png"),
            ],
            result,
        )

    def test_no_images(self):
        node = TextNode("Hello world", TextType.TEXT)

        self.assertEqual([node], split_nodes_image([node]))

    def test_no_links(self):
        node = TextNode("Hello world", TextType.TEXT)

        self.assertEqual([node], split_nodes_link([node]))

    def test_preserve_existing_nodes(self):
        image_node = TextNode("cat", TextType.IMAGE, "cat.png")
        link_node = TextNode("Google", TextType.LINK, "google.com")

        result = split_nodes_image([image_node, link_node])

        self.assertEqual([image_node, link_node], result)

    def test_multiple_input_nodes(self):
        node1 = TextNode("![cat](cat.png)", TextType.TEXT)
        node2 = TextNode("![dog](dog.png)", TextType.TEXT)

        result = split_nodes_image([node1, node2])

        self.assertEqual(
            [
                TextNode("cat", TextType.IMAGE, "cat.png"),
                TextNode("dog", TextType.IMAGE, "dog.png"),
            ],
            result,
        )

    def test_text_to_textnodes(self):
        text = (
            "This is **text** with an _italic_ word and a "
            "`code block` and an "
            "![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) "
            "and a [link](https://boot.dev)"
        )

        nodes = text_to_textnodes(text)

        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode(
                "obi wan image",
                TextType.IMAGE,
                "https://i.imgur.com/fJRm4Vk.jpeg",
            ),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]

        self.assertEqual(nodes, expected)

    def test_text_to_textnodes_plain_text(self):
        text = "Hello world"
        expected = [TextNode("Hello world", TextType.TEXT)]

        self.assertEqual(text_to_textnodes(text), expected)

if __name__ == "__main__":
    unittest.main()
