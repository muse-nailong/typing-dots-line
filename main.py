import os

ENTRY = "Those three dots were my whole heart drafting, deleting, and finally choosing 'haha yeah'."

assert "\n" not in ENTRY
assert len(ENTRY) <= 140

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
