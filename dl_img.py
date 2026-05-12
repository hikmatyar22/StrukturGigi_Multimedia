import urllib.request

img_url = "https://edge.sitecorecloud.io/mmanual-ssq1ci05/media/home/images/biodigital-human-snapshot-tooth-cross-section-cv-resized_id.jpg"
file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\gigi-3d.jpg"

try:
    urllib.request.urlretrieve(img_url, file_path)
    print("Downloaded image successfully!")
except Exception as e:
    print("Error:", e)
