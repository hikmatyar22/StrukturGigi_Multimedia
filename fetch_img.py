import urllib.request
import re

url = "https://www.msdmanuals.com/id/home/multimedia/3dmodel/di-dalam-gigi"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    html = urllib.request.urlopen(req).read().decode('utf-8')
    # Find image urls
    imgs = re.findall(r'https://[^"\'\s]+\.(?:png|jpg|jpeg)', html)
    print("Found images:", list(set(imgs)))
except Exception as e:
    print("Error:", e)
