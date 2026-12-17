# umbrella17 first-person vanishing excuse
import os
TEXT = (
    "I didn't vanish, I was drafted: a stranger grabbed me in the downpour, "
    "whispered 'you're coming with me,' and now I live by a new door, "
    "still dripping, waiting to be forgotten all over again."
)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(TEXT)
