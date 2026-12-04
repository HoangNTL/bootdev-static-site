
import os
import sys

from copystatic import copy_static_to_public
from markdown_to_html import markdown_to_html_node, extract_title


def generate_page(from_path, template_path, dest_path, basepath):
    print(
        f"Generating page from {from_path} "
        f"to {dest_path} using {template_path}"
    )

    # Read markdown file
    with open(from_path, "r", encoding="utf-8") as file:
        markdown = file.read()

    # Read template file
    with open(template_path, "r", encoding="utf-8") as file:
        template = file.read()

    # Convert markdown to HTML
    html_content = markdown_to_html_node(markdown).to_html()

    # Extract page title
    title = extract_title(markdown)

    # Replace template placeholders
    full_html = template.replace("{{ Title }}", title)
    full_html = full_html.replace("{{ Content }}", html_content)

    # Replace absolute paths with basepath
    full_html = full_html.replace('href="/', f'href="{basepath}')
    full_html = full_html.replace('src="/', f'src="{basepath}')

    # Create destination directory if necessary
    dest_dir = os.path.dirname(dest_path)
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)

    # Write generated HTML
    with open(dest_path, "w", encoding="utf-8") as file:
        file.write(full_html)


def generate_pages_recursive(
    dir_path_content,
    template_path,
    dest_dir_path,
    basepath
):
    # Create destination directory if it doesn't exist
    os.makedirs(dest_dir_path, exist_ok=True)

    # Get all entries in the current content directory
    entries = os.listdir(dir_path_content)

    for entry in entries:
        from_path = os.path.join(dir_path_content, entry)
        dest_path = os.path.join(dest_dir_path, entry)

        if os.path.isfile(from_path):
            # Only process Markdown files
            if entry.endswith(".md"):
                # Replace .md with .html
                dest_path = os.path.join(
                    dest_dir_path,
                    os.path.splitext(entry)[0] + ".html"
                )

                generate_page(
                    from_path,
                    template_path,
                    dest_path,
                    basepath
                )

        else:
            # Recursively process subdirectories
            generate_pages_recursive(
                from_path,
                template_path,
                dest_path,
                basepath
            )


def main():
    # Get basepath from command-line argument
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"

    # Copy static files to docs
    copy_static_to_public("static", "docs")

    # Generate HTML pages in docs
    generate_pages_recursive(
        "content",
        "template.html",
        "docs",
        basepath
    )


if __name__ == "__main__":
    main()

