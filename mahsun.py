import re
import requests
from urllib.parse import urljoin

BASE_DOMAIN_PREFIX = "https://andro.evrenesoglu"
BASE_DOMAIN_SUFFIX = ".click"

START_INDEX = 101
MAX_TRY_COUNT = 30  

# Çıktı dosyasının adını kanallar.m3u8 olarak güncelledik
OUTPUT_FILE = "kanallar2.m3u8"
BEIN_LOGO = "https://resmim.net/cdn/2026/07/22/ETtrXH.png"

CHANNELS = [
    # BeinSports
    {"name": "BeIN Sports 1", "logo": BEIN_LOGO, "group": "BeinSports", "path": "checklist/androstreamlivekral.m3u8"},
    {"name": "BeIN Sports 2", "logo": BEIN_LOGO, "group": "BeinSports", "path": "checklist/androstreamlivebs2.m3u8"},
    {"name": "BeIN Sports 3", "logo": BEIN_LOGO, "group": "BeinSports", "path": "checklist/androstreamlivebs3.m3u8"},
    {"name": "BeIN Sports 4", "logo": BEIN_LOGO, "group": "BeinSports", "path": "checklist/androstreamlivebs4.m3u8"},
    {"name": "BeIN Sports 5", "logo": BEIN_LOGO, "group": "BeinSports", "path": "checklist/androstreamlivebs5.m3u8"},
    {"name": "BeIN Sports 1 Max", "logo": BEIN_LOGO, "group": "BeinSports", "path": "androstreamlivebsm1.m3u8"},
    {"name": "BeIN Sports 2 Max", "logo": BEIN_LOGO, "group": "BeinSports", "path": "androstreamlivebsm2.m3u8"},
    
    # Exxen
    {"name": "Exxen Sports 1", "logo": "", "group": "Exxen", "path": "checklist/androstreamliveex1.m3u8"},
    {"name": "Exxen Sports 2", "logo": "", "group": "Exxen", "path": "checklist/androstreamliveex2.m3u8"},
    {"name": "Exxen Sports 3", "logo": "", "group": "Exxen", "path": "checklist/androstreamliveex3.m3u8"},
    {"name": "Exxen Sports 4", "logo": "", "group": "Exxen", "path": "checklist/androstreamliveex4.m3u8"},
    
    # S Sports
    {"name": "S Sports 1", "logo": "", "group": "S Sports", "path": "checklist/androstreamlivess1.m3u8"},
    {"name": "S Sports 2", "logo": "", "group": "S Sports", "path": "checklist/androstreamlivess2.m3u8"},
    
    # Tivibu
    {"name": "Tivibu Sports", "logo": "", "group": "Tivibu", "path": "checklist/androstreamlivets.m3u8"},
    {"name": "Tivibu Sports 1", "logo": "", "group": "Tivibu", "path": "checklist/androstreamlivets1.m3u8"},
    {"name": "Tivibu Sports 2", "logo": "", "group": "Tivibu", "path": "checklist/androstreamlivets2.m3u8"},
    {"name": "Tivibu Sports 3", "logo": "", "group": "Tivibu", "path": "checklist/androstreamlivets3.m3u8"},
    {"name": "Tivibu Sports 4", "logo": "", "group": "Tivibu", "path": "checklist/androstreamlivets4.m3u8"},
    
    # Spor
    {"name": "Smart Spor", "logo": "", "group": "Smart Sports", "path": "checklist/androstreamlivesm1.m3u8"},
    {"name": "Smart Spor 2", "logo": "", "group": "Smart Sports", "path": "checklist/androstreamlivesm2.m3u8"},
    {"name": "TRT Spor", "logo": "", "group": "TRT", "path": "checklist/androstreamlivetrts.m3u8"},
    {"name": "TRT Spor Yıldız", "logo": "", "group": "TRT", "path": "checklist/androstreamlivetrtsy.m3u8"},
    {"name": "NBA TV", "logo": "", "group": "NBA", "path": "androstreamlivenba.m3u8"},
    {"name": "Eurosport 1", "logo": "", "group": "Eurosport", "path": "androstreamlivees1.m3u8"},
    {"name": "Eurosport 2", "logo": "", "group": "Eurosport", "path": "androstreamlivees2.m3u8"},
    
    # Ulusal / Diğer
    {"name": "A Spor", "logo": "", "group": "Ulusal", "path": "checklist/androstreamliveas.m3u8"},
    {"name": "ATV", "logo": "", "group": "Ulusal", "path": "checklist/androstreamliveatv.m3u8"},
    {"name": "TV8", "logo": "", "group": "Ulusal", "path": "checklist/androstreamlivetv8.m3u8"},
    {"name": "TV8.5", "logo": "", "group": "Ulusal", "path": "checklist/androstreamlivetv85.m3u8"},
    {"name": "FB TV", "logo": "", "group": "Diğer", "path": "checklist/androstreamlivefbtv.m3u8"},
    {"name": "GS TV", "logo": "", "group": "Diğer", "path": "checklist/androstreamlivegstv.m3u8"},
    {"name": "TJK TV", "logo": "", "group": "Yarış", "path": "checklist/androstreamlivetjktv.m3u8"},
]

def get_active_andro_url():
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
    }
    for i in range(START_INDEX, START_INDEX + MAX_TRY_COUNT):
        test_url = f"{BASE_DOMAIN_PREFIX}{i}{BASE_DOMAIN_SUFFIX}"
        try:
            res = requests.get(test_url, headers=headers, timeout=4, allow_redirects=True)
            if res.status_code == 200 and len(res.history) == 0:
                final_url = res.url.rstrip('/')
                return final_url
        except Exception:
            continue
            
    return f"{BASE_DOMAIN_PREFIX}{START_INDEX}{BASE_DOMAIN_SUFFIX}"

def build_m3u():
    active_main_url = get_active_andro_url().rstrip('/') + '/'
    print(f"[✓] Kullanılacak Yayın Sunucusu: {active_main_url}")

    m3u_lines = [
        "#EXTM3U",
        "#EXTVLCOPT:http-user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
        f"#EXTVLCOPT:http-referrer={active_main_url}",
        "#EXT-X-USER-AGENT:Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
        f"#EXT-X-REFERER:{active_main_url}",
        f"#EXT-X-ORIGIN:{active_main_url.rstrip('/')}",
        ""
    ]

    for ch in CHANNELS:
        logo_str = f' tvg-logo="{ch["logo"]}"' if ch["logo"] else ' tvg-logo=""'
        extinf = f'#EXTINF:-1 tvg-name="{ch["name"]}"{logo_str} group-title="{ch["group"]}",{ch["name"]}'
        
        # urljoin her zaman doğru slash yapısını garantiler
        stream_link = urljoin(active_main_url, ch['path'].lstrip('/'))

        m3u_lines.append(extinf)
        m3u_lines.append(stream_link)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(m3u_lines) + "\n")

    print(f"[✓] {OUTPUT_FILE} dosyası başarıyla oluşturuldu.")

if __name__ == "__main__":
    build_m3u()
