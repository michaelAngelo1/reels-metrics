import json
import sys
import os
import time
import pandas as pd
import traceback as tc
from instagram import refs
from instagram.posts import get_details
from instagram.users import get_posts, get_profile
from sheets.read import read
from instagram.users import get_reels
from write import write

def get_reels_info(username, url):
    try:
        idx = url.find("Dg")
        code = url[idx:idx + 11]
        res = {}

        cursor = None 
        page = 1 
        while True:
            out = get_reels(user=username, cursor=cursor)
            for reel in out['reels']:
                if reel.get("code") == code:
                    res['username'] = reel['owner']['username']
                    res['post_date'] = reel['published_at'][0:10]
                    res['video_id'] = code
                    res['view_count'] = reel['stats']['play_count']
                    res['like_count'] = reel['stats']['like_count']
                    res['comment_count'] = reel['stats']['comment_count']
                    return res
            cursor = out.get("next_cursor")
            if not cursor:
                print(f"{code} not found after {page} pages")
                break
            print(f"page {page}: not here, next page...")
            page += 1
            time.sleep(1)
    except Exception as e:
        print(f"error on get_reels_info(): {e}")
        tc.print_exc()
        raise 

def main():
    try:
        data = read()
        data_df = pd.DataFrame(data)
        print(data_df.info())
        print(data_df.head(10))

        igr_df = data_df[(data_df['type'] == "IGR") & (data_df['url'].str.len() > 0)]
        res = []
        for d in data:
            if d['type'] == "IGR" and len(d['url']) > 0:
                user_obj = {
                    "id": None, 
                    "username": d['username']
                }
                res.append(get_reels_info(user_obj, d['url']))
        print("Res: ", res)

        write(res)
    except Exception as e:
        print(f"error on main(): {e}")


main()

