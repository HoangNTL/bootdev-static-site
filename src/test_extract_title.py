
import unittest

from markdown_to_html import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_extract_title(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_extract_title_with_whitespace(self):
        self.assertEqual(extract_title("#   Hello World  "), "Hello World")

    def test_extract_title_ignores_h2(self):
        markdown = "## Heading 2\n# Heading 1"
        self.assertEqual(extract_title(markdown), "Heading 1")

    def test_extract_title_not_found(self):
        with self.assertRaises(Exception):
            extract_title("## Heading 2\nSome paragraph")


if __name__ == "__main__":
    unittest.main()

