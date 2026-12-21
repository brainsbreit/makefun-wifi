import os

LINE = "The Wi-Fi died, and suddenly everyone in the house remembered they have legs, books, and each other."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
