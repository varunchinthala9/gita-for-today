"""Write VIDEOS.md (the video list) from poster/queue.json and the content files."""
import json, os, glob, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
q = json.load(open(f"{ROOT}/poster/queue.json", encoding="utf-8"))
content = {json.load(open(f, encoding="utf-8"))["id"]: json.load(open(f, encoding="utf-8")) for f in glob.glob(f"{ROOT}/pipeline/content/*.v4.json")}
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
rows = ["| # | Shloka | Takeaway | Status | Posted (IST) | Sanskrit |", "|---|---|---|---|---|---|"]
for i, p in enumerate(q["posts"], 1):
    c = content.get(p["id"], {})
    take = c.get("lang", {}).get("en", {}).get("lines", {}).get("b11", "")
    when = datetime.datetime.fromisoformat(p["posted"].replace("Z", "+00:00")).astimezone(IST).strftime("%Y-%m-%d %H:%M") if p.get("posted") else ""
    rows.append(f"| {i} | BG {p['id'][3:].replace('-', '.')} | {take} | {'Posted' if p.get('posted') else 'Queued'} | {when} | {c.get('sanskrit', [''])[0]} |")
open(f"{ROOT}/VIDEOS.md", "w", encoding="utf-8").write("# Gita for Today: video list\n\nEvery shloka appears once. `pipeline/pipeline/check_unique.py` refuses repeats.\n\n" + "\n".join(rows) + "\n")
print("\n".join(rows))
