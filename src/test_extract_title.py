import unittest
import re

def extract_title(markdown):
    """Extract h1 header from markdown text."""
    lines = markdown.split('\n')
    for line in lines:
        if re.match(r'^# [^#]', line):
            return line[1:].strip()
    raise ValueError("No h1 header found")

class TestExtractTitle(unittest.TestCase):

    def test_basic_h1_extraction(self):
        """Test extracting a simple h1 header."""
        result = extract_title("# Hello")
        self.assertEqual(result, "Hello")

    def test_h1_with_extra_whitespace(self):
        """Test h1 with extra spaces around the title."""
        result = extract_title("#   Spaced Title   ")
        self.assertEqual(result, "Spaced Title")

    def test_h1_in_multiline_markdown(self):
        """Test finding h1 in markdown with multiple lines."""
        markdown = """Some text before

# Main Title

Some content after"""
        result = extract_title(markdown)
        self.assertEqual(result, "Main Title")

    def test_h1_with_punctuation(self):
        """Test h1 header with punctuation in title."""
        result = extract_title("# Hello, World!")
        self.assertEqual(result, "Hello, World!")

    def test_no_h1_raises_exception(self):
        """Test that missing h1 raises ValueError."""
        with self.assertRaises(ValueError):
            extract_title("No headers here")

    def test_only_h2_and_h3_raises_exception(self):
        """Test that only h2/h3 headers raise exception."""
        markdown = """## This is h2
### This is h3
Some content"""
        with self.assertRaises(ValueError):
            extract_title(markdown)

    def test_h1_without_space_raises_exception(self):
        """Test that h1 without space after # raises exception."""
        with self.assertRaises(ValueError):
            extract_title("#NoSpace")

    def test_multiple_h1_returns_first(self):
        """Test that multiple h1 headers returns the first one."""
        markdown = """# First Title
Some content
# Second Title"""
        result = extract_title(markdown)
        self.assertEqual(result, "First Title")

    def test_h1_after_h2_still_found(self):
        """Test finding h1 even when it comes after other headers."""
        markdown = """## Some h2 header
# The Real Title
### Some h3"""
        result = extract_title(markdown)
        self.assertEqual(result, "The Real Title")

    def test_empty_string_raises_exception(self):
        """Test that empty string raises exception."""
        with self.assertRaises(ValueError):
            extract_title("")

    def test_whitespace_only_raises_exception(self):
        """Test that whitespace-only string raises exception."""
        with self.assertRaises(ValueError):
            extract_title("   \n  \t  ")

if __name__ == '__main__':
    unittest.main()