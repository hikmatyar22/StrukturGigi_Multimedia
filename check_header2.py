import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

match = re.search(r'header\s+h1\s*\{.*?\}', content)
if match:
    print("Found header h1 CSS:", match.group(0))

match2 = re.search(r'header\s+p\s*\{.*?\}', content)
if match2:
    print("Found header p CSS:", match2.group(0))

# Print header CSS block
match3 = re.search(r'header \{.*?\}', content, flags=re.DOTALL)
if match3:
    print("Header CSS:", match3.group(0))
