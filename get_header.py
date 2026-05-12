import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

match = re.search(r'<header>.*?</header>', content, flags=re.DOTALL)
if match:
    print("Header HTML:\n", match.group(0))

