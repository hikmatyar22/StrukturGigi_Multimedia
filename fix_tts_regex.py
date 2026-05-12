import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace the broken line
old_line = "textToRead = textToRead.replace(//g, ' mikro ').replace(/\\//g, ' atau ').replace(/mm2/g, ' milimeter persegi');"
new_line = "textToRead = textToRead.replace(/\\/g, ' atau ').replace(/mm2/g, ' milimeter persegi');"

content = content.replace(old_line, new_line)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Fixed syntax error caused by double slash comment in regex.")
