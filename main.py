# libre17 inspired perfume formula
import os
TEXT = (
    "Libre-inspired 'Dawn Libre' perfume, 100g total: ethanol 78g, distilled water 7g, "
    "bergamot oil 3g, lavender oil 4g, orange blossom absolute 3g, vanilla extract 2g, "
    "amber accord 2g, white musk 1g (78+7+3+4+3+2+2+1=100g). Blend oils into ethanol, add water, "
    "macerate 14 days in the dark, shaking daily, chill 24h, filter into a spray bottle. "
    "Patch test first: spray inner elbow, wait 24h, and do not use if itching or redness appears; avoid eyes and broken skin."
)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(TEXT)
