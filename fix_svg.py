import os

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace the specific CSS causing issues
old_css = """    .tooth-zone { transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1); cursor: pointer; filter: drop-shadow(0 0 0 rgba(0,0,0,0)); }
    .tooth-zone:hover { filter: drop-shadow(0 10px 15px rgba(0,0,0,0.15)) brightness(1.1); transform: scale(1.02); transform-origin: center; }
    .tooth-zone.active { filter: drop-shadow(0 15px 25px rgba(37,99,235,0.3)) brightness(1.15); }
    .tooth-zone.dimmed { opacity: 0.3; filter: grayscale(50%); }"""

new_css = """    .tooth-zone { transition: all 0.3s ease; cursor: pointer; stroke-opacity: 0.8; }
    .tooth-zone:hover { transform: scale(1.02); transform-origin: center; opacity: 0.9; stroke: #2563eb; stroke-width: 4px; stroke-opacity: 1; }
    .tooth-zone.active { transform: scale(1.02); transform-origin: center; stroke: #2563eb; stroke-width: 5px; stroke-opacity: 1; opacity: 1; }
    .tooth-zone.dimmed { opacity: 0.2; }"""

content = content.replace(old_css, new_css)

# Also ensure SVG is display block
svg_old = """    svg.tooth-svg {
      width: 100%; height: 100%; max-width: 900px; max-height: 900px;
      transition: transform 0.1s ease-out;
    }"""
    
svg_new = """    svg.tooth-svg {
      display: block;
      width: 100%; height: 100%; max-width: 900px; max-height: 900px;
      transition: transform 0.1s ease-out;
      overflow: visible;
    }"""
    
content = content.replace(svg_old, svg_new)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Simplified SVG CSS to fix disappearing issue.")
