import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

match = re.search(r'function openQuiz\(\).*?\{.*?\}', content, flags=re.DOTALL)
if match:
    print(match.group(0))
else:
    print("Not found")
