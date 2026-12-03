from pathlib import Path

TEXT = "One bottle, and sunlight goes from 'lethal' to 'lovely' — beach day, no bursting into flames required."

out = Path("output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(TEXT, encoding="utf-8")
