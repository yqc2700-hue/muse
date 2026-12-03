from pathlib import Path

TEXT = "Toast bread at 2 AM, butter it in the dark, eat it over the sink like a raccoon with Wi-Fi — serves one, judges none."

out = Path("output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(TEXT, encoding="utf-8")
