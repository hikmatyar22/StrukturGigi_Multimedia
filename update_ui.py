import os
import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Change Left Panel to float over the right panel, or just remove the left panel and create a floating info box.
# Instead of removing the left panel completely (which contains the menu), we can make it a slide-out drawer, 
# and make the SVG fullscreen.

# Let's rewrite the CSS for layout
new_css = """
    /* Main Layout */
    #app-body {
      display: flex;
      flex: 1;
      overflow: hidden;
      position: relative;
    }
    
    /* Left Panel becomes a slide-out drawer */
    #left-panel {
      position: absolute;
      left: 0;
      top: 0;
      height: 100%;
      width: 350px;
      background-color: rgba(255, 255, 255, 0.95);
      backdrop-filter: blur(10px);
      border-right: 1px solid var(--border);
      display: flex;
      flex-direction: column;
      z-index: 20;
      transform: translateX(-100%);
      transition: transform 0.3s ease;
      box-shadow: 5px 0 15px rgba(0,0,0,0.05);
    }
    #left-panel.open {
      transform: translateX(0);
    }
    
    /* Toggle button for menu */
    #menu-toggle {
      position: absolute;
      left: 20px;
      top: 20px;
      background: var(--panel);
      border: 1px solid var(--border);
      color: var(--text-main);
      width: 40px; height: 40px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 1.2rem;
      display: flex; align-items: center; justify-content: center;
      z-index: 15;
      box-shadow: 0 4px 6px rgba(0,0,0,0.05);
    }
    
    /* Right Panel (SVG) becomes Fullscreen */
    #right-panel {
      width: 100%;
      height: 100%;
      position: absolute;
      top: 0; left: 0;
      background-color: var(--bg);
      overflow: hidden;
      z-index: 5;
    }
    
    /* Floating Info Card (replaces old detail-card) */
    #detail-card {
      position: absolute;
      background: rgba(255, 255, 255, 0.95);
      backdrop-filter: blur(10px);
      border: 1px solid var(--border);
      padding: 20px;
      border-radius: 12px;
      width: 350px;
      box-shadow: 0 10px 30px rgba(0,0,0,0.1);
      z-index: 30;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.3s ease, transform 0.3s ease;
      transform: scale(0.95);
      /* Default position */
      right: 30px;
      top: 30px;
    }
    #detail-card.active {
      opacity: 1;
      pointer-events: auto;
      transform: scale(1);
    }
"""

# Replace the layout CSS
content = re.sub(r'/\* Main Layout \*/.*?#detail-card\.active.*?\}', new_css, content, flags=re.DOTALL)

# Add Menu Toggle button to HTML
menu_btn_html = '''
    <div id="app-body">
      <button id="menu-toggle" onclick="document.getElementById('left-panel').classList.toggle('open')">☰</button>
'''
content = content.replace('<div id="app-body">', menu_btn_html)

# Update the JS selectStructure to not move the nav items logic since it might be hidden, 
# and maybe position the card near the click? 
# Actually, a fixed position on the right side is better so it doesn't cover the tooth.
# The CSS above sets it to `right: 30px; top: 30px;` which is perfect.

# Also, let's remove the translate(100%) logic from old detail card close/open if any, but CSS handles it via opacity now.

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated to fullscreen floating UI")
