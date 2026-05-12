import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Fix openQuiz bug
content = content.replace("document.getElementById('left-panel').classList.remove('open');", "")

# Add onclick to SVG elements
content = content.replace('id="svg-alveolar" class="tooth-zone"', 'id="svg-alveolar" class="tooth-zone" onclick="selectStructure(\'alveolar\')"')
content = content.replace('id="svg-ligament" class="tooth-zone"', 'id="svg-ligament" class="tooth-zone" onclick="selectStructure(\'ligament\')"')
content = content.replace('id="svg-gingiva" class="tooth-zone"', 'id="svg-gingiva" class="tooth-zone" onclick="selectStructure(\'gingiva\')"')
content = content.replace('id="svg-cementum" class="tooth-zone"', 'id="svg-cementum" class="tooth-zone" onclick="selectStructure(\'cementum\')"')
content = content.replace('id="svg-dentin" class="tooth-zone"', 'id="svg-dentin" class="tooth-zone" onclick="selectStructure(\'dentin\')"')
content = content.replace('id="svg-enamel" class="tooth-zone"', 'id="svg-enamel" class="tooth-zone" onclick="selectStructure(\'enamel\')"')
content = content.replace('id="svg-pulpa" class="tooth-zone"', 'id="svg-pulpa" class="tooth-zone" onclick="selectStructure(\'pulpa\')"')

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Fixed JS errors and added onclick to SVG shapes.")
