import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Remove Left Panel CSS
content = re.sub(r'/\* Left Slide-out Menu \*/.*?/\* Right Panel \(SVG View\) \*/', '/* Right Panel (SVG View) */', content, flags=re.DOTALL)

# 2. Update Quiz Button CSS
old_quiz_css = ".quiz-fab { position: fixed; right: 30px; bottom: 30px; background: linear-gradient(135deg, #f97316, #ea580c); color: white; padding: 15px 28px; border-radius: 30px; cursor: pointer; font-weight: 700; font-size: 1.1rem; box-shadow: 0 10px 25px rgba(234, 88, 12, 0.3); z-index: 50; transition: all 0.3s; display: flex; align-items: center; gap: 10px; }"
new_quiz_css = ".quiz-fab { position: absolute; left: 20px; top: 20px; background: linear-gradient(135deg, #f97316, #ea580c); color: white; padding: 12px 24px; border-radius: 12px; cursor: pointer; font-weight: 700; font-size: 1rem; box-shadow: 0 8px 16px rgba(234, 88, 12, 0.2); z-index: 50; transition: all 0.3s; display: flex; align-items: center; gap: 10px; border: 1px solid rgba(255,255,255,0.2); }"
content = content.replace(old_quiz_css, new_quiz_css)

# 3. Remove Left Panel HTML
left_panel_html_regex = r'<button id="menu-toggle".*?</aside>'
content = re.sub(left_panel_html_regex, '', content, flags=re.DOTALL)

# 4. Remove JS related to Left Panel
content = re.sub(r'function toggleNav\(el\).*?\}', '', content, flags=re.DOTALL)
content = re.sub(r'// Nav Interactions.*?\}\);', '', content, flags=re.DOTALL)
content = re.sub(r"document\.querySelectorAll\('\.nav-item'\)\.forEach\(n => n\.classList\.remove\('active'\)\);", '', content, flags=re.DOTALL)
content = re.sub(r"const navItem = document\.querySelector\(`\.nav-item\[data-id=\"\$\{id\}\"\]`\);\s*if\(navItem\) navItem\.classList\.add\('active'\);", '', content, flags=re.DOTALL)
content = re.sub(r"document\.querySelectorAll\('\.nav-item'\)\.forEach\(n => n\.classList\.remove\('active'\)\);", '', content, flags=re.DOTALL)

content = re.sub(r'// Search.*?\}\);', '', content, flags=re.DOTALL)
content = re.sub(r'// Progress UI.*?updateProgressUI\(\);', '', content, flags=re.DOTALL)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Removed hamburger menu and moved Quiz to top left.")
