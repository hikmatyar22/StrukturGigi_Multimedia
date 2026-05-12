import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace iframe with SVG Image Map
svg_image_map = """
          <div id="svg-container">
            <svg class="tooth-svg" viewBox="0 0 1200 800" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:100%; max-width:800px; max-height:800px; transform-style: preserve-3d; transition: transform 0.1s ease-out;">
              <!-- Gambar Referensi (Pastikan file bernama gigi-3d.png) -->
              <image href="gigi-3d.png" width="1200" height="800" x="0" y="0" preserveAspectRatio="xMidYMid slice" />

              <style>
                .hitbox { fill: transparent; cursor: pointer; transition: fill 0.3s ease; }
                .hitbox:hover, .hitbox.active { fill: rgba(79, 156, 249, 0.4); }
              </style>

              <polygon id="svg-enamel" class="tooth-zone hitbox" data-id="enamel" onclick="selectStructure('enamel')" points="500,250 600,250 630,300 580,350 480,350 450,300" />
              <polygon id="svg-dentin" class="tooth-zone hitbox" data-id="dentin" onclick="selectStructure('dentin')" points="480,350 580,350 600,450 560,550 500,550 460,450" />
              <polygon id="svg-pulpa" class="tooth-zone hitbox" data-id="pulpa" onclick="selectStructure('pulpa')" points="500,380 560,380 570,450 540,500 520,500 490,450" />
              <polygon id="svg-akar" class="tooth-zone hitbox" data-id="akar" onclick="selectStructure('akar')" points="520,500 540,500 560,650 500,650" />
              <polygon id="svg-cementum" class="tooth-zone hitbox" data-id="cementum" onclick="selectStructure('cementum')" points="450,450 460,450 500,550 500,650 480,650 460,550" />
              <polygon id="svg-ligament" class="tooth-zone hitbox" data-id="ligament" onclick="selectStructure('ligament')" points="430,450 450,450 460,550 480,650 450,650 420,550" />
              <polygon id="svg-gingiva" class="tooth-zone hitbox" data-id="gingiva" onclick="selectStructure('gingiva')" points="200,300 450,400 400,550 150,450" />
              <polygon id="svg-alveolar" class="tooth-zone hitbox" data-id="alveolar" onclick="selectStructure('alveolar')" points="150,500 400,600 600,650 900,500 900,750 150,750" />
            </svg>
          </div>
"""

# Find the right-panel to replace its content
content = re.sub(r'<main id="right-panel">.*?</main>', f'<main id="right-panel">{svg_image_map}</main>', content, flags=re.DOTALL)

# Re-add the Pseudo 3D JS logic
js_zoom = """
    // UI LOGIC
    let currentId = null;
    let zoomLevel = 1;
    const svgContainer = document.getElementById('svg-container');
    const svg = document.querySelector('.tooth-svg');
    const tooltip = document.getElementById('tooltip');
    
    // 3D Parallax Interaction
    let rotateX = 0;
    let rotateY = 0;

    svgContainer.addEventListener('mousemove', (e) => {
      const rect = svgContainer.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      const centerX = rect.width / 2;
      const centerY = rect.height / 2;
      rotateX = ((y - centerY) / centerY) * -15; 
      rotateY = ((x - centerX) / centerX) * 15;
      applyTransform();
    });

    svgContainer.addEventListener('mouseleave', () => {
      rotateX = 0; rotateY = 0;
      applyTransform();
    });

    function applyTransform() {
      svg.style.transform = `scale(${zoomLevel}) rotateX(${rotateX}deg) rotateY(${rotateY}deg)`;
    }

    function toggleNav(el) {
"""

content = content.replace("    // UI LOGIC\n    let currentId = null;", js_zoom)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Reverted to Image Map")
