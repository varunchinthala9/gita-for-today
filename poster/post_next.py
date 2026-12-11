"""Publish the next unposted reel from poster/queue.json to Instagram (Instagram API with Instagram Login).

Env:
  IG_TOKEN    access token (GitHub secret): either an Instagram-login token, or a system-user token
              from "Instagram API with Unified login" (never expires)
  IG_USER_ID  Instagram account ID (needed for the system-user token; then calls go to graph.facebook.com)
  PAGES_BASE  public base URL where videos/ is served, e.g. https://<user>.github.io/<repo>
  DRY_RUN     "1" = only check the token and print what would be posted
"""
import json, os, sys, time, datetime
import requests
from zoneinfo import ZoneInfo

# Posting slots (local time windows). Scheduled runs fire several times inside each window, because GitHub
# can start scheduled runs late or drop them; the first run in a window posts, later ones see the slot is done.
SLOTS = [("de", "Europe/Berlin", (12, 0), (15, 0)),   # Germany: 12:00, catch-up until 14:59
         ("in", "Asia/Kolkata", (19, 30), (22, 0))]   # India: 19:30, catch-up until 21:59


def current_slot(now_utc):
    for name, tz, start, end in SLOTS:
        t = now_utc.astimezone(ZoneInfo(tz))
        if start <= (t.hour, t.minute) < end:
            return f"{name}-{t:%Y-%m-%d}"
    return None

# Instagram-login tokens start with "IG" and use graph.instagram.com; Facebook/system-user tokens ("EAA…") use graph.facebook.com
API = ("https://graph.instagram.com/v23.0" if os.environ.get("IG_TOKEN", "").startswith("IG")
       else "https://graph.facebook.com/v23.0")
QUEUE = os.path.join(os.path.dirname(__file__), "queue.json")


def call(method, path, **params):
    params["access_token"] = os.environ["IG_TOKEN"]
    r = requests.request(method, f"{API}/{path}", params=params, timeout=60)
    data = r.json()
    if r.status_code >= 400 or "error" in data:
        sys.exit(f"Instagram API error on {path}: {json.dumps(data.get('error', data))}")
    return data


def main():
    q = json.load(open(QUEUE, encoding="utf-8"))
    slot = current_slot(datetime.datetime.now(datetime.timezone.utc))
    if os.environ.get("SCHEDULED") == "1":
        if not slot:
            print("SKIP: outside the posting windows"); return
        if any(p.get("slot") == slot for p in q["posts"]):
            print(f"SKIP: slot {slot} already posted"); return
    print("Run at", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "| dry run:", os.environ.get("DRY_RUN"))
    want = os.environ.get("POST_ID", "").strip()
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    # new reels can carry "hold_until" (UTC): a review window before they may go out automatically
    ready = lambda p: want or not p.get("hold_until") or p["hold_until"] <= now
    nxt = next((p for p in q["posts"] if not p.get("posted") and (not want or p["id"] == want) and ready(p)), None)
    if os.environ.get("IG_USER_ID"):
        acct = call("GET", os.environ["IG_USER_ID"], fields="id,username")
        me = {"user_id": acct["id"], "username": acct.get("username", "?")}
    else:
        me = call("GET", "me", fields="user_id,username")
    print(f"Logged in as @{me['username']} ({me['user_id']})")
    if not nxt:
        print("Queue is empty: nothing to post.")
        return
    url = f"{os.environ['PAGES_BASE'].rstrip('/')}/{nxt['video']}"
    print(f"Next: {nxt['id']} -> {url}")
    head = requests.head(url, timeout=30, allow_redirects=True)
    print(f"Video URL check: HTTP {head.status_code}, {head.headers.get('content-type')}")
    if os.environ.get("DRY_RUN") == "1":
        print("Dry run: not posting.\n---\n" + nxt["caption"])
        return
    if head.status_code != 200:
        sys.exit(f"Video not reachable at {url} (HTTP {head.status_code})")
    c = call("POST", f"{me['user_id']}/media", media_type="REELS", video_url=url, caption=nxt["caption"],
             share_to_feed="true", is_ai_generated="true")
    cid = c["id"]
    for _ in range(60):  # Instagram fetches and processes the video; wait until it's ready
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
    nxt["posted"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    nxt["media_id"] = pub["id"]
    if slot:
        nxt["slot"] = slot
    json.dump(q, open(QUEUE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"Published {nxt['id']} as media {pub['id']}")


if __name__ == "__main__":
    main()
