from pathlib import Path

ENTRY = (
    "The Wi-Fi died, and my family finally met the mysterious "
    "people who have been living in our house all along."
)

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
