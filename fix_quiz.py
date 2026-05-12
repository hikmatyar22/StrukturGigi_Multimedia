import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace CSS
old_css = ".quiz-fab { position: absolute; left: 20px; top: 20px; background: linear-gradient(135deg, #f97316, #ea580c); color: white; padding: 12px 24px; border-radius: 12px; cursor: pointer; font-weight: 700; font-size: 1rem; box-shadow: 0 8px 16px rgba(234, 88, 12, 0.2); z-index: 50; transition: all 0.3s; display: flex; align-items: center; gap: 10px; border: 1px solid rgba(255,255,255,0.2); }"
new_css = ".quiz-fab { position: absolute; left: 30px; top: 30px; background: #ffffff; color: #2563eb; padding: 12px 24px; border-radius: 12px; cursor: pointer; font-weight: 700; font-size: 1rem; box-shadow: 0 8px 16px rgba(0,0,0,0.06); z-index: 50; transition: all 0.3s; display: flex; align-items: center; gap: 10px; border: 1px solid #e2e8f0; }\n    .quiz-fab:hover { transform: translateY(-3px); box-shadow: 0 15px 30px rgba(0,0,0,0.1); }"

content = content.replace(old_css, new_css)
# In case it has the :hover rule already:
content = re.sub(r'\.quiz-fab:hover \{ transform: translateY\(-3px\); box-shadow: 0 15px 30px rgba\(234, 88, 12, 0\.4\); \}', '', content)

# Move HTML element
quiz_html = '<div class="quiz-fab" onclick="openQuiz()"><span>📝</span> Kuis Interaktif</div>'
content = content.replace(quiz_html, '') # Remove from bottom

# Insert right after <div id="app-body">
content = content.replace('<div id="app-body">', f'<div id="app-body">\n      {quiz_html}')

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated quiz button styling and placement.")
