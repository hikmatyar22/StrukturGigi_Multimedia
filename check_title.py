import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

match = re.search(r'<h2.*?>Kuis Anatomi Gigi</h2>', content)
if match:
    print("Found HTML:", match.group(0))

match_css = re.search(r'\.modal-header\s*h2\s*\{.*?\}', content)
if match_css:
    print("Found CSS:", match_css.group(0))

