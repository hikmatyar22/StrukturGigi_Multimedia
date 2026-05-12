import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Let's print out the exact <svg> definition
match = re.search(r'(<svg[^>]*>).*?(<defs>.*?</defs>)', content, flags=re.DOTALL)
if match:
    print(match.group(1))
    print(match.group(2)[:200] + "...")
else:
    print("Could not find SVG structure.")

print("\n--- SVG CSS ---")
match_css = re.search(r'svg\.tooth-svg {[^}]*}', content)
if match_css:
    print(match_css.group(0))

print("\n--- Container CSS ---")
match_container_css = re.search(r'#svg-container {[^}]*}', content)
if match_container_css:
    print(match_container_css.group(0))

