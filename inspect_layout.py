import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

print("--- #app-body ---")
match = re.search(r'#app-body {[^}]*}', content)
if match:
    print(match.group(0))

print("\n--- Right Panel CSS ---")
match = re.search(r'#right-panel {[^}]*}', content)
if match:
    print(match.group(0))

