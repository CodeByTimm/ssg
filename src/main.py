import os
import shutil
import sys

from textnode import TextNode, TextType
from generate_page import generate_page


def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = '/'
    
    dir_path_static = f'./static'
    dir_path_content = f'./content'
    dir_path_public = f'./docs'
    dir_path_template = f'./template.html'

    #clean public dir
    clear_directory(dir_path_public)

    #copy files form static to public
    copy_static(dir_path_static, dir_path_public)

    #copy dirs and fiiles from content to public
    copy_content_dirs(dir_path_content, dir_path_template, dir_path_public, basepath)






def clear_directory(directory):
    # clear public dir by deleting current public directory and making a new one

    public_exists = os.path.exists(directory)

    if public_exists:
        shutil.rmtree(directory)

    os.mkdir(directory)

def copy_static(source, destination):
    if not os.path.exists(source):
        raise Exception("source does not exist")
    
    dir_contents = os.listdir(source)

    for item in dir_contents:
        item_path = f"{source}/{item}"
        if os.path.isfile(item_path):
            shutil.copy(item_path, destination)
        else:
            new_destination = f"{destination}/{item}"
            os.mkdir(new_destination)
            copy_static(item_path, new_destination)


def copy_content_dirs(source, template, destination, basepath):
    if not os.path.exists(source):
        raise Exception("source does not exist")

    dir_contents = os.listdir(source)

    for item in dir_contents:
        if item.startswith('.'):
            continue
        else:
            item_path = f"{source}/{item}"
            if os.path.isfile(item_path) and item_path.endswith('.md'):
                new_file = item[:-3] + '.html'
                dest_path = f"{destination}/{new_file}"
                generate_page(item_path, template, dest_path, basepath)
            else:
                new_destination = f"{destination}/{item}"
                os.mkdir(new_destination)
                copy_content_dirs(item_path, template, new_destination, basepath)


main()
