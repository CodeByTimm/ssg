import os, shutil

from markdown_blocks import markdown_to_html_node
from htmlnode import *
from extract_title import extract_title


def generate_page(from_path, template_path, dest_path):
    print(f'Generating page from {from_path} to {dest_path} using {template_path}')

    md_object = open(from_path, 'r')
    md_content = md_object.read()
    md_object.close()

    root_file_path = '/Users/Personal/course/ssg'
    template_object = open('/'.join([root_file_path, template_path]), 'r')
    template_content = template_object.read()
    template_object.close()

    html_string = markdown_to_html_node(md_content).to_html()
    webpage_title_string = extract_title(md_content)

    template_content = template_content.replace('{{ Title }}', webpage_title_string)
    template_content = template_content.replace('{{ Content }}', html_string)

    with open(dest_path, 'w') as f:
        f.write(template_content)

