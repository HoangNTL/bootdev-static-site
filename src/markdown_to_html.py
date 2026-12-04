import re

from markdown_to_blocks import (
    markdown_to_blocks,
    block_to_block_type,
    BlockType,
)
from inline_markdown import text_to_textnodes
from textnode import text_node_to_html_node, TextNode, TextType
from parentnode import ParentNode


def text_to_children(text):
    """
    Convert inline markdown text into a list of HTMLNodes.
    """
    text_nodes = text_to_textnodes(text)

    children = []

    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        children.append(html_node)

    return children


def block_to_html_node(block):
    """
    Convert a single markdown block into an HTMLNode.
    """
    block_type = block_to_block_type(block)

    # Paragraph
    if block_type == BlockType.PARAGRAPH:
        text = " ".join(block.split("\n"))
        children = text_to_children(text)

        return ParentNode("p", children)

    # Heading
    if block_type == BlockType.HEADING:
        match = re.match(r"^(#{1,6}) (.*)$", block)

        level = len(match.group(1))
        text = match.group(2)

        children = text_to_children(text)

        return ParentNode(f"h{level}", children)

    # Code
    if block_type == BlockType.CODE:
        code_text = block[4:-3]

        code_node = text_node_to_html_node(
            TextNode(code_text, TextType.TEXT)
        )

        code_parent = ParentNode("code", [code_node])

        return ParentNode("pre", [code_parent])

    # Quote
    if block_type == BlockType.QUOTE:
        lines = block.split("\n")

        text_lines = []

        for line in lines:
            if line.startswith("> "):
                text_lines.append(line[2:])
            else:
                text_lines.append(line[1:])

        text = " ".join(text_lines)
        children = text_to_children(text)

        return ParentNode("blockquote", children)

    # Unordered list
    if block_type == BlockType.UNORDERED_LIST:
        lines = block.split("\n")

        list_items = []

        for line in lines:
            text = line[2:]
            children = text_to_children(text)

            list_items.append(ParentNode("li", children))

        return ParentNode("ul", list_items)

    # Ordered list
    if block_type == BlockType.ORDERED_LIST:
        lines = block.split("\n")

        list_items = []

        for line in lines:
            text = re.sub(r"^\d+\. ", "", line)
            children = text_to_children(text)

            list_items.append(ParentNode("li", children))

        return ParentNode("ol", list_items)


def markdown_to_html_node(markdown):
    """
    Convert a full markdown document into a single HTML ParentNode.
    """
    blocks = markdown_to_blocks(markdown)

    html_children = []

    for block in blocks:
        html_node = block_to_html_node(block)
        html_children.append(html_node)

    return ParentNode("div", html_children)


def extract_title(markdown):
    lines = markdown.split("\n")

    for line in lines:
        line = line.strip()

        if line.startswith("#") and not line.startswith("##"):
            return line[1:].strip()

    raise Exception("No h1 header found in markdown")
