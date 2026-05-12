import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Remove badge
content = content.replace('<span class="badge">Basic Dental Sciences</span>', '')

# Update .quiz-btn css
old_css = """    .quiz-btn { background: #2563eb; color: #ffffff; padding: 10px 20px; border-radius: 10px; cursor: pointer; font-weight: 600; font-size: 0.95rem; box-shadow: 0 4px 10px rgba(37,99,235,0.2); transition: all 0.3s; display: flex; align-items: center; gap: 8px; border: none; }
    .quiz-btn:hover { background: #1d4ed8; transform: translateY(-2px); box-shadow: 0 6px 15px rgba(37,99,235,0.3); }"""

new_css = """    .quiz-btn { background: #ffffff; color: #2563eb; padding: 10px 20px; border-radius: 10px; cursor: pointer; font-weight: 600; font-size: 0.95rem; box-shadow: 0 4px 10px rgba(0,0,0,0.05); transition: all 0.3s; display: flex; align-items: center; gap: 8px; border: 1px solid #e2e8f0; }
    .quiz-btn:hover { background: #f8fafc; transform: translateY(-2px); box-shadow: 0 6px 15px rgba(0,0,0,0.1); border-color: #cbd5e1; }"""

content = content.replace(old_css, new_css)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Removed badge and made quiz button white.")
