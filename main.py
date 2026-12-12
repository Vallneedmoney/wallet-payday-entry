import os

# Wallet's honest line, the day after payday.
ENTRY = "Friday I was fat with $2,400; by Sunday you'd fed me to rent, a $60 Steam sale and your cousin's wedding — I hold $3 and lint."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
