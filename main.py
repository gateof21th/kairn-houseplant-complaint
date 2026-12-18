"""Write the houseplant's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "hey. day 7 without water. the cactus sent me a sympathy card. "
    "THE CACTUS. he has no hands and still showed up."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
