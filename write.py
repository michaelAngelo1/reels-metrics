import traceback as tc

import gspread

from sheets.read import KEY_FILE, SHEET_ID, WORKSHEET_GID

FIRST_ROW = 3  # header row, same start as read()


def write(data):
    try:
        client = gspread.service_account(filename=KEY_FILE)
        sheet = client.open_by_key(SHEET_ID).get_worksheet_by_id(WORKSHEET_GID)
        rows = sheet.get(f"E{FIRST_ROW}:H", pad_values=True)  # E=Username ... H=Video Link

        updates = []
        for d in data:
            if not d:  # reel not found
                continue
            for i, r in enumerate(rows):
                username, url = r[0].strip().lstrip("@").lower(), r[3]
                if username == d["username"].lower() and d["video_id"] in url:
                    row = FIRST_ROW + i
                    # I=Act. Post Date, J=Views, K=Likes, L=Comments, Q=Video ID
                    updates.append({"range": f"I{row}:L{row}", "values": [[d["post_date"], d["view_count"], d["like_count"], d["comment_count"]]]})
                    updates.append({"range": f"Q{row}", "values": [[d["video_id"]]]})
                    break
            else:
                print(f"no matching row for {d['username']} {d['video_id']}")

        if updates:
            sheet.batch_update(updates, value_input_option="USER_ENTERED")
        print(f"wrote {len(updates) // 2} rows")
    except Exception as e:
        print(f"error on write(): {e}")
        tc.print_exc()
        raise
