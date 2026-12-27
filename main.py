from pathlib import Path

late_reply_line = "Sorry — I drafted the perfect reply, admired it for three hours, then sent it to myself for approval."
late_reply_path = Path("/output/entry.txt")
late_reply_path.parent.mkdir(parents=True, exist_ok=True)
late_reply_path.write_text(late_reply_line.strip())
