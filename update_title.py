import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

old_html = '<h2 style="color:var(--accent); margin-bottom:25px; font-size:1.8rem;">Kuis Anatomi Gigi</h2>'
new_html = '<h2 style="color:#0f172a; margin-bottom:25px; font-size:1.8rem;">Kuis Anatomi Gigi</h2>'

content = content.replace(old_html, new_html)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated quiz title color to black.")
