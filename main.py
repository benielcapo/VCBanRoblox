import requests
import time
import datetime

UNIX_TIMESTAMP = int(time.time())
API_URL = "https://voice.roblox.com/v1/settings"
COOKIE = "YourCookie (read README.md)"

def get_general_data():
    headers = {
        "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "es,es-ES;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
        "cache-control": "max-age=0",
        "cookie": f"{COOKIE}",
        "priority": "u=0, i",
        "sec-ch-ua": "\"Chromium\";v=\"140\", \"Not=A?Brand\";v=\"24\", \"Microsoft Edge\";v=\"140\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "document",
        "sec-fetch-mode": "navigate",
        "sec-fetch-site": "none",
        "sec-fetch-user": "?1",
        "upgrade-insecure-requests": "1",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0",
    }
    req = requests.get(API_URL, headers=headers)
    return req.json()

def get_h_m_s_left(ban_expire_unix, current_time_unix):
    remaining = ban_expire_unix - current_time_unix
    if remaining < 0:
        remaining = 0
    hours = remaining // 3600
    minutes = (remaining % 3600) // 60
    seconds = remaining % 60
    return hours, minutes, seconds

def check_ban_time():
    data = get_general_data()
    is_banned = data["isBanned"]
    if not is_banned:
        print("You are not banned!")
        return
    ban_data = data["bannedUntil"]
    secs = ban_data["Seconds"]
    human_timestamp = datetime.datetime.fromtimestamp(secs)
    print(human_timestamp)
    hours, minutes, seconds = get_h_m_s_left(secs, UNIX_TIMESTAMP)
    print(f"Time left: {hours:02d}:{minutes:02d}:{seconds:02d} ({human_timestamp})")

check_ban_time()
