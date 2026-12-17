# dependency17 one more package excuse
import os
TEXT = (
    "I know I said no more dependencies, but this one tiny package "
    "does dates, time zones, and my last shred of stability. "
    "Installing it is basically deleting future bugs."
)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(TEXT)
