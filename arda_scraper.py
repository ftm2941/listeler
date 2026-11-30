import json
import re
import requests

TARGET_URL = "https://selcuksports180.top"
OUTPUT_FILE = "kanallar_arda.m3u8"
API_URL = "https://teletv15.top/load/yayinlink.php?id="
FALLBACK_BASE = "https://css.d6e3ess4e065k2.help"

# Kanal adı, teletv id'si, logo
channels = [
    ("Bein Sports 1", "bein-sports-1", "https://resmim.net/cdn/2026/07/22/ETtrXH.png"),
    ("Bein Sports 2", "bein-sports-2", "https://resmim.net/cdn/2026/07/22/ETtrXH.png"),
    ("Bein Sports 3", "bein-sports-3", "https://resmim.net/cdn/2026/07/22/ETtrXH.png"),
    ("Bein Sports 4", "bein-sports-4", "https://resmim.net/cdn/2026/07/22/ETtrXH.png"),
    ("Bein Sports 5", "bein-sports-5", "https://resmim.net/cdn/2026/07/22/ETtrXH.png"),
    ("Bein Sports Max 1", "bein-sports-max-1", "https://resmim.net/cdn/2026/07/22/ETtrXH.png"),
    ("Bein Sports Max 2", "bein-sports-max-2", "https://resmim.net/cdn/2026/07/22/ETtrXH.png"),
    ("S Sport", "s-sport", "https://yt3.googleusercontent.com/vJ6tfodHaOIAQbgPIN6Oa0cPUk5gdFAuXbLEPxMlnthgOQ2tBr8FU2UweMk-ksmyKiW3bIiFyRU=s900-c-k-c0x00ffffff-no-rj"),
    ("S Sport 2", "s-sport-2", "https://yt3.googleusercontent.com/vJ6tfodHaOIAQbgPIN6Oa0cPUk5gdFAuXbLEPxMlnthgOQ2tBr8FU2UweMk-ksmyKiW3bIiFyRU=s900-c-k-c0x00ffffff-no-rj"),
    ("TRT Spor", "trt-spor", "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQjuGO-ReknxTi5qGL5Y2gaAfXj3HfGoRcgBzcnGFLow29NQxwFk_gUGls&s=10"),
    ("TRT 1", "trt-1", "https://www.trt.net.tr/_nuxt/img/trt-1-televizyon-kanali.4c9c3dd.png"),
    ("A Spor", "a-spor", "https://cdn.aptoide.com/imgs/5/0/d/50d4bfd3c109b25b96c8e95c4d9d7df9_icon.png"),
]

# API id -> fallback path segmenti
FALLBACK_PATHS = {
    "bein-sports-1": "beyin1",
    "bein-sports-2": "b2",
    "bein-sports-3": "b3",
    "bein-sports-4": "b4",
    "bein-sports-5": "b5",
    "bein-sports-max-1": "bm1",
    "bein-sports-max-2": "bm2",
    "s-sport": "ss",
    "s-sport-2": "ss2",
    "trt-spor": "trtspor",
    "trt-1": "trt1",
    "a-spor": "aspor",
}


def normalize_url(url):
    url = url.replace("\\/", "/")
    # https:// kismini koruyarak cift slashlari tekillestir
    url = re.sub(r"(?<!:)/{2,}", "/", url)
    return url


def fetch_stream_url(api_id):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Referer": TARGET_URL + "/",
    }
    try:
        res = requests.get(API_URL + api_id, headers=headers, timeout=10)
        res.raise_for_status()
        data = res.json()
        stream_url = data.get("deismackanal") or data.get("stream") or ""
        if stream_url:
            return normalize_url(stream_url)
    except Exception as e:
        print(f"[-] {api_id} icin API hatasi: {e}")

    # Yedek: bilinen base domain + path segmenti
    seg = FALLBACK_PATHS.get(api_id)
    if seg:
        return f"{FALLBACK_BASE}/{seg}/tracks-v1a1/mono.m3u8"
    return None


def generate_playlist():
    m3u_lines = [
        "#EXTM3U",
        "#EXTVLCOPT:http-user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        f"#EXTVLCOPT:http-referrer={TARGET_URL}",
        "",
    ]

    valid_count = 0
    for name, api_id, logo in channels:
        stream_url = fetch_stream_url(api_id)
        if not stream_url:
            print(f"[-] Atlandi: {name}")
            continue

        extinf = f'#EXTINF:-1 tvg-name="{name}" tvg-logo="{logo}" group-title="BeinSports",{name}'
        m3u_lines.append(extinf)
        m3u_lines.append(stream_url)
        valid_count += 1
        print(f"[+] Eklendi: {name} -> {stream_url}")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(m3u_lines) + "\n")

    print(f"[✓] Toplam {valid_count} kanal '{OUTPUT_FILE}' dosyasına yazıldı.")


if __name__ == "__main__":
    generate_playlist()