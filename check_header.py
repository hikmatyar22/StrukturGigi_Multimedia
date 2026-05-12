import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

match = re.search(r'header\s+p\s*\{.*?\}', content)
if match:
    print("Found header p CSS:", match.group(0))
else:
    print("header p CSS not found")

