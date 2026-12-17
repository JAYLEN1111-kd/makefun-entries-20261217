# pillow17 midnight text
import os
TEXT = (
    "It's me, your pillow. "
    "You flipped me to the cool side three times, "
    "so legally I'm awake now. Phone down, eyes shut."
)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(TEXT)
