import os

ENTRY = "Sorry — I told everyone it was 90% done on Tuesday, then spent Wednesday and Thursday in meetings protecting that lie instead of doing the other 90%."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
print(ENTRY)
