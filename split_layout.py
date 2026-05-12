import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace #svg-container CSS
old_svg_container = """    #svg-container {
      width: 100%; height: 100%; display: flex; justify-content: center; align-items: center;
      transition: transform 0.5s cubic-bezier(0.16, 1, 0.3, 1);
    }
    #svg-container.shifted {
      transform: translateX(-22%);
    }"""

new_svg_container = """    #svg-container {
      width: 100%; height: 100%; display: flex; justify-content: center; align-items: center;
      transition: width 0.5s cubic-bezier(0.16, 1, 0.3, 1);
    }
    #svg-container.shifted {
      width: 50%;
    }"""

content = content.replace(old_svg_container, new_svg_container)

# Replace #detail-card CSS
old_detail_card = """    /* Floating Info Card */
    #detail-card {
      position: absolute; right: 40px; top: 50%; width: 550px; max-height: 85vh; overflow-y: auto;
      background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(25px);
      border: 1px solid rgba(255,255,255,0.6); border-radius: 20px;
      padding: 35px; box-shadow: 0 20px 40px rgba(0,0,0,0.1), 0 1px 3px rgba(0,0,0,0.05);
      z-index: 30; opacity: 0; pointer-events: none;
      transform: translateY(calc(-50% - 20px)) scale(0.95); transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
    }
    #detail-card::-webkit-scrollbar { width: 6px; }
    #detail-card::-webkit-scrollbar-track { background: transparent; }
    #detail-card::-webkit-scrollbar-thumb { background: rgba(0,0,0,0.15); border-radius: 10px; }
    #detail-card.active { opacity: 1; pointer-events: auto; transform: translateY(-50%) scale(1); }"""

new_detail_card = """    /* Floating Info Card */
    #detail-card {
      position: absolute; right: 2%; top: 3%; width: 46%; height: 94%; overflow-y: auto;
      background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(25px);
      border: 1px solid rgba(255,255,255,0.6); border-radius: 20px;
      padding: 40px; box-shadow: -10px 0 40px rgba(0,0,0,0.05);
      z-index: 30; pointer-events: none;
      transform: translateX(120%); transition: transform 0.5s cubic-bezier(0.16, 1, 0.3, 1);
    }
    #detail-card::-webkit-scrollbar { width: 6px; }
    #detail-card::-webkit-scrollbar-track { background: transparent; }
    #detail-card::-webkit-scrollbar-thumb { background: rgba(0,0,0,0.15); border-radius: 10px; }
    #detail-card.active { transform: translateX(0); pointer-events: auto; }"""

content = content.replace(old_detail_card, new_detail_card)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated layout to perfectly split 50/50 without awkward gaps.")
