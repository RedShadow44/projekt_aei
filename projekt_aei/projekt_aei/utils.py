from collections import Counter
# from .clp3 import clp
import re

def frequency_list_clp(files):
    counter = Counter()
    for file_path in files:
        with open(file_path, encoding="utf-8") as f:
            text = f.read().lower()
        tokens = re.findall(r'\b[\wąęćłńóśźż]+\b', text, flags=re.UNICODE)
        for token in tokens:
            # ids = clp.rec(token)
            # lemma = clp.bform(ids[0]) if ids else token
            # counter[lemma] += 1
            counter[token] += 1
    return counter