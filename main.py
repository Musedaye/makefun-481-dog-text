import os

LINE = "i have watched your dating life from this couch since March. the one who stepped on my tail is banned. the cheese one stays. i decide."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
