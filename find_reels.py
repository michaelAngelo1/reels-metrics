import json
import sys
import time

from instagram import refs
from instagram.users import get_reels

user = refs.resolve_user(sys.argv[1])
code = sys.argv[2]
cursor = None
page = 1

print(user)

while True:
    out = get_reels(user, cursor=cursor)
    for reel in out["reels"]:
        print("reel code: ", reel.get("code"))
        if reel.get("code") == code:
            print(json.dumps(reel, ensure_ascii=False, indent=4))
            sys.exit(0)
    cursor = out.get("next_cursor")
    if not cursor:
        print(f"{code} not found after {page} pages")
        sys.exit(1)
    print(f"page {page}: not here, next page...", file=sys.stderr)
    page += 1
    time.sleep(1)