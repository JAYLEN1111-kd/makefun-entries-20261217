# cron17 every-minute excuse
import os
TEXT = (
    "The cron job runs every minute because "
    "I set * * * * * as a placeholder, "
    "then got attached to the minute-by-minute logs."
)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(TEXT)
