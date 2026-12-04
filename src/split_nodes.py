
from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode],
    delimiter: str,
    text_type: TextType
) -> list[TextNode]:

    new_nodes = []

    for old_node in old_nodes:

        # Only split TEXT nodes
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        # Split text using delimiter
        split_text = old_node.text.split(delimiter)

        # Odd number of delimiters means invalid Markdown
        if len(split_text) % 2 == 0:
            raise ValueError(
                f"Invalid Markdown: missing closing delimiter {delimiter}"
            )

        for i, text in enumerate(split_text):

            if text == "":
                continue

            if i % 2 == 0:
                new_nodes.append(
                    TextNode(text, TextType.TEXT)
                )
            else:
                new_nodes.append(
                    TextNode(text, text_type)
                )

    return new_nodes
