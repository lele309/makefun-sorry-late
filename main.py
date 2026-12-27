from pathlib import Path

tardy_note = "Sorry — I typed a reply so good I had to sit with it, then my phone buried it under 400 photos of my own screenshots."
tardy_target = Path("/output/entry.txt")
tardy_target.parent.mkdir(parents=True, exist_ok=True)
tardy_target.write_text(tardy_note.strip())
