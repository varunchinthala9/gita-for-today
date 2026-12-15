"""Post one video as an Instagram story.
Scheduled mode (AUTO=1): the story clip (videos/stories/<id>_story.mp4, the reel's shloka part) of the reel
posted 1:45-6 h ago, if that story is not posted yet. Daily Claude tasks trigger this ~2 h after each reel.
Manual mode: the video path (relative to the Pages site, e.g. videos/stories/BG-2-47_story.mp4) comes from poster/story-now.txt.
Each posted story is logged in poster/stories.json, and the same file is not posted twice unless STORY_FORCE=1.
Env as post_next.py: IG_TOKEN, IG_USER_ID, PAGES_BASE, DRY_RUN.
"""
import os, sys, json, time, datetime
import requests
sys.path.insert(0, os.path.dirname(__file__))
from post_next import call

LOG = os.path.join(os.path.dirname(__file__), "stories.json")


def auto_pick(log):
    q = json.load(open(os.path.join(os.path.dirname(__file__), "queue.json"), encoding="utf-8"))
    now = datetime.datetime.now(datetime.timezone.utc)
    done = {s["video"] for s in log["stories"]}
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for p in sorted((p for p in q["posts"] if p.get("posted")), key=lambda p: p["posted"], reverse=True):
        age = now - datetime.datetime.strptime(p["posted"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
        path = f"videos/stories/{p['id']}_story.mp4"
        if datetime.timedelta(hours=1, minutes=45) <= age <= datetime.timedelta(hours=6) and path not in done \
                and os.path.exists(os.path.join(root, path)):
            print(f"Story for reel {p['id']} (posted {p['posted']}, {age.seconds // 60} min ago)")
            return path
    return None


def main():
    if os.environ.get("AUTO") == "1":
        log0 = json.load(open(LOG, encoding="utf-8")) if os.path.exists(LOG) else {"stories": []}
        path = auto_pick(log0)
        if not path:
            print("SKIP: no reel posted 1:45-6 h ago is waiting for its story"); return
    else:
        path = open(os.path.join(os.path.dirname(__file__), "story-now.txt"), encoding="utf-8").readline().strip()
    if not path:
        sys.exit("story-now.txt is empty: put the video path on its first line")
    log = json.load(open(LOG, encoding="utf-8")) if os.path.exists(LOG) else {"stories": []}
    if any(s["video"] == path for s in log["stories"]) and os.environ.get("STORY_FORCE") != "1":
        print(f"SKIP: {path} was already posted as a story"); return
    if os.environ.get("IG_USER_ID"):
        acct = call("GET", os.environ["IG_USER_ID"], fields="id,username")
        me = {"user_id": acct["id"], "username": acct.get("username", "?")}
    else:
        me = call("GET", "me", fields="user_id,username")
    print(f"Logged in as @{me['username']} ({me['user_id']})")
    url = f"{os.environ['PAGES_BASE'].rstrip('/')}/{path}"
    head = requests.head(url, timeout=30, allow_redirects=True)
    print(f"Story video: {url} -> HTTP {head.status_code}, {head.headers.get('content-type')}")
    if os.environ.get("DRY_RUN") == "1":
        print("Dry run: not posting."); return
    if head.status_code != 200:
        sys.exit(f"Video not reachable at {url} (HTTP {head.status_code})")
    c = call("POST", f"{me['user_id']}/media", media_type="STORIES", video_url=url)
    cid = c["id"]
    for _ in range(60):
        st = call("GET", cid, fields="status_code,status")
        print("container status:", st.get("status_code"))
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") in ("ERROR", "EXPIRED"):
            sys.exit(f"Processing failed: {st}")
        time.sleep(10)
    else:
        sys.exit("Timed out waiting for Instagram to process the video")
    pub = call("POST", f"{me['user_id']}/media_publish", creation_id=cid)
    log["stories"].append({"video": path, "media_id": pub["id"],
                           "posted": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")})
    json.dump(log, open(LOG, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"Published story {path} as media {pub['id']}")


if __name__ == "__main__":
    main()
