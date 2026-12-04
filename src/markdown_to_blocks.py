import re
from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(block):
    lines = block.split("\n")

    # 1. Heading
    if re.match(r"^#{1,6} .+", block):
        return BlockType.HEADING

    # 2. Code block
    if block.startswith("```\n") and block.endswith("\n```"):
        return BlockType.CODE

    # 3. Quote block
    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    # 4. Unordered list
    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    # 5. Ordered list
    if all(re.match(r"^\d+\. ", line) for line in lines):
        expected_number = 1

        for line in lines:
            match = re.match(r"^(\d+)\. ", line)

            if int(match.group(1)) != expected_number:
                return BlockType.PARAGRAPH

            expected_number += 1

        return BlockType.ORDERED_LIST

    # 6. Default
    return BlockType.PARAGRAPH


def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")

    result = []

    for block in blocks:
        block = block.strip()

        if block:
            result.append(block)

    return result
