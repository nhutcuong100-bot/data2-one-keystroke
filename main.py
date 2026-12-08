import os

LINE = "I renamed all 847 variables to data2, so deleting dead code and deleting the whole app is now one efficient keystroke, and the app has been gone for three days."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
