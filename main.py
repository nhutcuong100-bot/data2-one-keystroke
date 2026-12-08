import os

LINE = "I renamed all 847 variables to data2, so deleting dead code and deleting the whole app is now one efficient keystroke, and the app has been gone for three days."

MAX_LEN = 200
assert 1 <= len(LINE) <= MAX_LEN

OUT_PATH = "/output/entry.txt"

os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
with open(OUT_PATH, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
