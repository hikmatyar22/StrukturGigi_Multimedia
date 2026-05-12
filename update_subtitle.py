import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Add header p CSS
css_new = """    header h1 { font-size: 1.5rem; display: flex; align-items: center; gap: 10px; font-weight: 700; color: #1e293b; }
    header p { font-size: 1.15rem; color: #475569; font-weight: 500; margin-top: 5px; letter-spacing: 0.3px; }"""

content = content.replace('header h1 { font-size: 1.5rem; display: flex; align-items: center; gap: 10px; font-weight: 700; color: #1e293b; }', css_new)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated subtitle size.")
