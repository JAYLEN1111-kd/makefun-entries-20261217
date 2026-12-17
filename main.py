# grandma17 funny text
import os
TEXT = (
    "Grandma: I sent you a photo of my lunch, "
    "but it's just my thumb in close-up again. "
    "Anyway, eat more, you're too thin."
)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(TEXT)
