import os
import shutil


def copy_static_to_public(src, dest):
    # Delete destination directory if it exists
    if os.path.exists(dest):
        shutil.rmtree(dest)

    # Create destination directory
    os.mkdir(dest)

    # Copy all contents recursively
    _copy_contents(src, dest)


def _copy_contents(src, dest):
    for item in os.listdir(src):
        src_path = os.path.join(src, item)
        dest_path = os.path.join(dest, item)

        if os.path.isfile(src_path):
            print(f"Copying file: {src_path} -> {dest_path}")
            shutil.copy(src_path, dest_path)

        else:
            print(f"Creating directory: {dest_path}")
            os.mkdir(dest_path)

            _copy_contents(src_path, dest_path)
