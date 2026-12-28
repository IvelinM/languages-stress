"""Търси дума във всичките й форми: python3 find.py удари"""
import pathlib
import re
import sys

MARKS = re.compile("[\u0300\u0301]")
FOLDERS = {"nouns": "съществително", "verbs": "глагол", "adjectives": "прилагателно", "adverbs": "наречие",
           "names": "име", "numerals": "числително", "pronouns": "местоимение", "other": "друго"}

if len(sys.argv) != 2:
    sys.exit(__doc__)
wanted = MARKS.sub("", sys.argv[1]).lower()
found = False
for path in sorted(pathlib.Path(__file__).parent.glob("Bulgarian/*/*.txt")):
    text = path.read_text(encoding="utf-8")
    if wanted not in MARKS.sub("", text).lower():
        continue
    word = ""
    for line in text.splitlines():
        if not line.startswith(" "):
            word = line
            continue
        label, _, forms = line.strip().partition(": ")
        for position, form in enumerate(forms.split(", ")):
            if MARKS.sub("", form).lower() == wanted:
                found = True
                person = ""
                if label in ("сегашно", "минало свършено", "минало несвършено"):
                    person = f", {position % 3 + 1} л. {'ед' if position < 3 else 'мн'}. ч."
                print(f"{form}: {FOLDERS[path.parent.name]} {word}, {label}{person}")
if not found:
    print("Няма такава дума.")
