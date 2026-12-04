import unittest

from markdown_to_html import markdown_to_html_node


class TestMarkdownToHTML(unittest.TestCase):

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p>"
            "<p>This is another paragraph with <i>italic</i> text and "
            "<code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><pre><code>This is text that _should_ remain\n"
            "the **same** even with inline stuff\n"
            "</code></pre></div>",
        )

    def test_heading(self):
        md = "# Hello World"

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><h1>Hello World</h1></div>",
        )

    def test_heading_with_inline_markdown(self):
        md = "## Hello **World**"

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><h2>Hello <b>World</b></h2></div>",
        )

    def test_quote(self):
        md = """> First line
> Second line
> Third line"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><blockquote>First line Second line Third line"
            "</blockquote></div>",
        )

    def test_unordered_list(self):
        md = """- Apple
- Banana
- Orange"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><ul><li>Apple</li><li>Banana</li>"
            "<li>Orange</li></ul></div>",
        )

    def test_ordered_list(self):
        md = """1. First
2. Second
3. Third"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><ol><li>First</li><li>Second</li>"
            "<li>Third</li></ol></div>",
        )

    def test_multiple_block_types(self):
        md = """# Title

This is a paragraph.

- Item 1
- Item 2

> A quote"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><h1>Title</h1>"
            "<p>This is a paragraph.</p>"
            "<ul><li>Item 1</li><li>Item 2</li></ul>"
            "<blockquote>A quote</blockquote></div>",
        )

    def test_empty_markdown(self):
        node = markdown_to_html_node("")

        self.assertEqual(
            node.to_html(),
            "<div></div>",
        )


if __name__ == "__main__":
    unittest.main()

