# cookie17 last Christmas cookie excuse
import os
TEXT = (
    "I didn't eat the last cookie; "
    "I rescued it from going stale "
    "and gave it a warm, heroic finale."
)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(TEXT)
