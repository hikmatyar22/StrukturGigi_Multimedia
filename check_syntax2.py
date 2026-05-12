import re
import traceback

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Extract all script tags
scripts = re.findall(r'<script>(.*?)</script>', content, flags=re.DOTALL)
for i, script in enumerate(scripts):
    with open(f"temp_script_{i}.js", "w", encoding="utf-8") as f_js:
        f_js.write(script)

print(f"Extracted {len(scripts)} scripts")
