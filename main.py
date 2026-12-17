import os

TEXT = """I did not vanish in the rain; a gust swept me to a bus stop, which offered shelter, and I stayed because you only hold me when you need me."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
