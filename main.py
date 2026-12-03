from pathlib import Path

TEXT = "You skipped watering me for three days and I'm the dramatic one? I am literally wilting on camera, Brenda."

out = Path("output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(TEXT, encoding="utf-8")
