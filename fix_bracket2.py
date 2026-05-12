import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Fix the stray bracket near closeCard
content = re.sub(r'\}\s*\n*\s*\}\);\s*\n*\s*// Quiz Logic', '}\n\n// Quiz Logic', content)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Removed second stray bracket.")
