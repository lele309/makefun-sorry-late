from pathlib import Path

late_excuse = "Sorry, I read your message, composed a brilliant reply in my head, and my thumb filed it under 'sent, probably.'"
late_path = Path("/output/entry.txt")
late_path.parent.mkdir(parents=True, exist_ok=True)
late_path.write_text(late_excuse.strip())
