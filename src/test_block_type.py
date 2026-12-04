import unittest

from markdown_to_blocks import BlockType, block_to_block_type


class TestBlockToBlockType(unittest.TestCase):

    def test_heading(self):
        self.assertEqual(
            block_to_block_type("### This is a heading"),
            BlockType.HEADING
        )

    def test_heading_levels(self):
        for i in range(1, 7):
            block = "#" * i + " Heading"
            self.assertEqual(
                block_to_block_type(block),
                BlockType.HEADING
            )

    def test_invalid_heading(self):
        self.assertEqual(
            block_to_block_type("####### Invalid heading"),
            BlockType.PARAGRAPH
        )

        self.assertEqual(
            block_to_block_type("#No space"),
            BlockType.PARAGRAPH
        )

    def test_code(self):
        block = """```
print("Hello")
print("World")
```"""

        self.assertEqual(
            block_to_block_type(block),
            BlockType.CODE
        )

    def test_quote(self):
        block = """> First line
> Second line
>Third line"""

        self.assertEqual(
            block_to_block_type(block),
            BlockType.QUOTE
        )

    def test_invalid_quote(self):
        block = """> First line
Second line
> Third line"""

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_unordered_list(self):
        block = """- Item 1
- Item 2
- Item 3"""

        self.assertEqual(
            block_to_block_type(block),
            BlockType.UNORDERED_LIST
        )

    def test_invalid_unordered_list(self):
        block = """- Item 1
Item 2
- Item 3"""

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_ordered_list(self):
        block = """1. First
2. Second
3. Third"""

        self.assertEqual(
            block_to_block_type(block),
            BlockType.ORDERED_LIST
        )

    def test_ordered_list_must_start_at_one(self):
        block = """2. First
3. Second"""

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_ordered_list_must_increment(self):
        block = """1. First
3. Second
4. Third"""

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_paragraph(self):
        block = "This is a normal paragraph."

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )


if __name__ == "__main__":
    unittest.main()
