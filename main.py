import os
from pathlib import Path

text = "I'm not stuck between floors; I'm taking my legally required break, and frankly, after carrying all your emotional baggage, I've earned it."
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(text, encoding="utf-8")
