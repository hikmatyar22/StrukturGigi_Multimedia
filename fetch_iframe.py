import urllib.request
import re

url = "https://www.msdmanuals.com/id/home/multimedia/3dmodel/di-dalam-gigi"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    html = urllib.request.urlopen(req).read().decode('utf-8')
    iframe_match = re.search(r'<iframe[^>]+src="([^"]+human\.biodigital\.com[^"]+)"', html)
    if iframe_match:
        print("FOUND URL:", iframe_match.group(1))
    else:
        print("No iframe found.")
except Exception as e:
    print("Error:", e)
