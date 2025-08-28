import re

def extract_title(markdown):
    lines = markdown.split('\n\n')
    for line in lines:
        if re.match(r'^# ', line):
            return line.lstrip('#').strip()
    raise Exception('h1 header not found')