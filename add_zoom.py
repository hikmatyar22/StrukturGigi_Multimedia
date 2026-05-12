import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add CSS
css_new = """
    /* Zoom Controls */
    .zoom-controls { position: absolute; left: 30px; top: 50%; transform: translateY(-50%); display: flex; flex-direction: column; gap: 12px; z-index: 20; }
    .zoom-controls button { width: 50px; height: 50px; border-radius: 50%; border: none; background: #ffffff; color: #0f172a; font-size: 1.5rem; font-weight: bold; cursor: pointer; box-shadow: 0 4px 12px rgba(0,0,0,0.1); display: flex; justify-content: center; align-items: center; transition: all 0.2s; border: 1px solid #e2e8f0; }
    .zoom-controls button:hover { background: #f8fafc; transform: scale(1.1); box-shadow: 0 6px 16px rgba(0,0,0,0.15); }
    .zoom-controls button:active { transform: scale(0.95); }
    .tooth-svg { transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1); transform-origin: center center; }
"""
content = content.replace("  </style>", css_new + "\n  </style>")

# 2. Add HTML
html_old = """<div id="svg-container">"""
html_new = """<div id="svg-container">
          <div class="zoom-controls">
            <button onclick="zoomTooth(0.2)" title="Zoom In">+</button>
            <button onclick="zoomTooth(-0.2)" title="Zoom Out">−</button>
            <button onclick="resetZoom()" title="Reset Size">⟲</button>
          </div>"""
content = content.replace(html_old, html_new)

# 3. Add JS
js_code = """
    // Zoom Logic
    let currentZoom = 1;
    function zoomTooth(amount) {
      currentZoom += amount;
      if (currentZoom < 0.5) currentZoom = 0.5; // Min zoom
      if (currentZoom > 2.5) currentZoom = 2.5; // Max zoom
      document.querySelector('.tooth-svg').style.transform = `scale(${currentZoom})`;
    }
    function resetZoom() {
      currentZoom = 1;
      document.querySelector('.tooth-svg').style.transform = `scale(1)`;
    }
"""
content = content.replace("// UI LOGIC", js_code + "\n    // UI LOGIC")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Added Zoom controls.")
