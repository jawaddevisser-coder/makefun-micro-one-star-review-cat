"""One-star review, written by the cat, entry for make.fun.

Writes the review to /output/entry.txt for the judge.
"""
import os

# 21 words, 104 characters: the cat's one-star review of the home office.
LINE = "One star: warm keyboard, but the human sits on it all day and my food bowl has been empty since Tuesday."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
