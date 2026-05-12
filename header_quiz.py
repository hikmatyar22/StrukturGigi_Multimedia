import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Remove the old .quiz-fab CSS
content = re.sub(r'\.quiz-fab \{.*?\}', '', content, flags=re.DOTALL)
content = re.sub(r'\.quiz-fab:hover \{.*?\}', '', content, flags=re.DOTALL)

# 2. Add new .quiz-btn CSS
new_css = """
    .quiz-btn { background: #2563eb; color: #ffffff; padding: 10px 20px; border-radius: 10px; cursor: pointer; font-weight: 600; font-size: 0.95rem; box-shadow: 0 4px 10px rgba(37,99,235,0.2); transition: all 0.3s; display: flex; align-items: center; gap: 8px; border: none; }
    .quiz-btn:hover { background: #1d4ed8; transform: translateY(-2px); box-shadow: 0 6px 15px rgba(37,99,235,0.3); }
"""
content = re.sub(r'</style>', new_css + '\n  </style>', content)

# 3. Remove the old HTML quiz-fab
content = re.sub(r'<div class="quiz-fab".*?</div>', '', content)

# 4. Inject into the header
header_old = """      <div><span class="badge">Basic Dental Sciences</span></div>"""
header_new = """      <div style="display: flex; gap: 15px; align-items: center;">
        <span class="badge">Basic Dental Sciences</span>
        <button class="quiz-btn" onclick="openQuiz()"><span>📝</span> Kuis Interaktif</button>
      </div>"""
content = content.replace(header_old, header_new)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Moved Quiz button to header.")
