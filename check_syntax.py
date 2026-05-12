import re
import traceback

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Extract all script tags
scripts = re.findall(r'<script>(.*?)</script>', content, flags=re.DOTALL)
for i, script in enumerate(scripts):
    try:
        # We can't really execute browser JS in python without PyV8 or Node,
        # but we can look for obvious syntax errors like unclosed brackets by saving it to a file and running `node -c`
        with open(f"temp_script_{i}.js", "w", encoding="utf-8") as f_js:
            f_js.write(script)
    except Exception as e:
        print("Error saving script:", e)

