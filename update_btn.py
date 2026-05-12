import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update HTML
content = content.replace('<button class="quiz-btn" onclick="openQuiz()"><span>📝</span> Kuis Interaktif</button>', 
                          '<button class="quiz-btn" onclick="openQuiz()">Kuis Interaktif</button>')

# 2. Update CSS
old_css = """    .quiz-btn { background: #ffffff; color: #2563eb; padding: 10px 20px; border-radius: 10px; cursor: pointer; font-weight: 600; font-size: 0.95rem; box-shadow: 0 4px 10px rgba(0,0,0,0.05); transition: all 0.3s; display: flex; align-items: center; gap: 8px; border: 1px solid #e2e8f0; }"""
new_css = """    .quiz-btn { background: #ffffff; color: #0f172a; padding: 12px 26px; border-radius: 12px; cursor: pointer; font-weight: 700; font-size: 1.15rem; box-shadow: 0 4px 10px rgba(0,0,0,0.05); transition: all 0.3s; display: flex; align-items: center; justify-content: center; border: 1px solid #e2e8f0; letter-spacing: 0.5px; }"""

content = content.replace(old_css, new_css)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated quiz button text, color, and size.")
