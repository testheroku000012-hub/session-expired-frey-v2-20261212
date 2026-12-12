import os

PARTS = [
    "Session expired. We lost your 47-minute application,",
    "but kept enough memory to advertise that exact job back to you.",
]
LINE = " ".join(PARTS)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as entry:
    entry.write(LINE)
