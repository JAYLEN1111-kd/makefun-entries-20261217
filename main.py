import os

TEXT = """I didn't vanish in the rain—I finally took the day off you never gave me, and that puddle soaking your shoes is my resignation letter."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
