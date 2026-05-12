import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Remove the stray closing brackets
old_str = """});

function selectStructure(id) {"""

new_str = """function selectStructure(id) {"""

if old_str in content:
    content = content.replace(old_str, new_str)
    
    # Also check if there are any other stray brackets
    content = re.sub(r'\s*\}\);\s*\n\s*function selectStructure', '\n\nfunction selectStructure', content)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Fixed stray bracket.")
else:
    # Use regex
    content = re.sub(r'\}\);\s*\n\s*function selectStructure', '\n\nfunction selectStructure', content)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Fixed stray bracket via regex.")

