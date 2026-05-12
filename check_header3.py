import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

match = re.search(r'header p \{.*?\}', content)
if match:
    print("Found header p CSS:", match.group(0))
else:
    match = re.search(r'header p.*', content)
    if match:
        print("Found something matching header p:", match.group(0))
    else:
        print("No header p CSS found at all.")

match2 = re.search(r'<p>Eksplorasi Interaktif.*?</p>', content)
if match2:
    print("Found HTML:", match2.group(0))
else:
    match2 = re.search(r'<p.*?>Eksplorasi Interaktif.*?</p>', content)
    if match2:
        print("Found HTML:", match2.group(0))

