import os

LINE = (
    "Sorry — I polished the easy 80% three times to avoid the hard 20% "
    "I didn't understand, called it 'nearly done,' and the deadline "
    "fact-checked me; you'll have the real thing by 3."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
