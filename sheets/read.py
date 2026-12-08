import os

import gspread

SHEET_ID = "1_uISVgzQNTD20cytrN41Yk3uuMGEYbOwqDPE4ZfYIRI"
WORKSHEET_GID = 676505448
KEY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "service_account.json")


def read():
    try:
        client = gspread.service_account(filename=KEY_FILE)
        sheet = client.open_by_key(SHEET_ID).get_worksheet_by_id(WORKSHEET_GID)
        rows = sheet.get("D3:H", pad_values=True)
        return [{"type": r[0], "username": r[1], "url": r[4]} for r in rows if r[1]]
    except Exception as e:
        print(f"error on read(): {e}")
        return []


if __name__ == "__main__":
    for r in read():
        print(r)