import os

ENTRY = 'I leaned toward the others as the door shut. "Is he gone yet?"'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
