from pathlib import Path

TEXT = "I rang at 6 AM sharp — you snoozed me with the reflexes of a trained assassin."

out = Path("output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(TEXT, encoding="utf-8")



