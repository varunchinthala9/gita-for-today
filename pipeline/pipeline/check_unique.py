"""Refuse a shloka that already has a video.
Usage: python check_unique.py BG-2-48 [content.v4.json]
Checks the id (chapter.verse) and the Sanskrit first line against poster/queue.json and every content file."""
import sys, os, json, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # repo root


def key(vid):
    m = re.search(r"(\d+)\D+(\d+)", vid)
    return f"{int(m.group(1))}.{int(m.group(2))}" if m else vid


def norm(t):
    return re.sub(r"[\s।॥०-९\d]", "", t)


def main(vid, content=None):
    used = {}
    q = json.load(open(f"{ROOT}/poster/queue.json", encoding="utf-8"))
    for p in q["posts"]:
        used[key(p["id"])] = f"queue ({'posted' if p.get('posted') else 'queued'})"
    lines = {}
    for f in glob.glob(f"{ROOT}/pipeline/content/*.v4.json"):
        c = json.load(open(f, encoding="utf-8"))
        if key(c["id"]) != key(vid):
            lines[norm(c["sanskrit"][0])] = c["id"]
    if key(vid) in used:
        sys.exit(f"DUPLICATE: BG {key(vid)} already has a video ({used[key(vid)]}). Pick another shloka.")
    if content:
        c = json.load(open(content, encoding="utf-8"))
        if norm(c["sanskrit"][0]) in lines:
            sys.exit(f"DUPLICATE: same Sanskrit text as {lines[norm(c['sanskrit'][0])]}.")
    print(f"OK: BG {key(vid)} is new. Already used: " + ", ".join(sorted(used, key=lambda k: tuple(int(x) for x in k.split('.')) if re.fullmatch(r"\d+\.\d+", k) else (999, 0))))


if __name__ == "__main__":
    main(*sys.argv[1:3])
