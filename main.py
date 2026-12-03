from pathlib import Path

TEXT = "I told my bed 'just five more minutes' at 7 AM; we reached a settlement at 10:30."

out = Path("output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(TEXT, encoding="utf-8")



