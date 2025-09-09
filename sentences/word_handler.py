"""@@@TODO."""
import re

def split_words(word):
    """@@@TODO. I'm a docstring."""
    syllables = re.findall(r'[aeiouy]+', word)
    if len(syllables) == 1:
        return True
    return False
    ...