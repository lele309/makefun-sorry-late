from pathlib import Path

keys_line = "Sorry I'm late: I left on time, then remembered my keys, my charger, and finally that today was the day."
keys_path = Path("/output/entry.txt")
keys_path.parent.mkdir(parents=True, exist_ok=True)
keys_path.write_text(keys_line.strip())
