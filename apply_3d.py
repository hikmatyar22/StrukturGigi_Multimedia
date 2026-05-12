import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update CSS
css_update = """
    /* SVG Container for Pan/Zoom */
    #svg-container {
      width: 100%;
      height: 100%;
      display: flex;
      justify-content: center;
      align-items: center;
      cursor: grab;
      perspective: 1200px; /* Enable 3D space */
    }
    #svg-container:active { cursor: grabbing; }
    
    svg.tooth-svg {
      width: 100%;
      height: 100%;
      max-width: 800px;
      max-height: 800px;
      transition: transform 0.1s ease-out; /* Smooth follow */
      transform-style: preserve-3d;
    }
"""

content = re.sub(r'/\* SVG Container for Pan/Zoom \*/.*?transform: transform 0\.3s ease;.*?\}', css_update, content, flags=re.DOTALL)

# Because my regex might fail if `transform: transform 0.3s ease;` is `transition: transform 0.3s ease;` 
# Let's use a safer regex or string replace.

old_css = """    /* SVG Container for Pan/Zoom */
    #svg-container {
      width: 100%;
      height: 100%;
      display: flex;
      justify-content: center;
      align-items: center;
      cursor: grab;
    }
    #svg-container:active { cursor: grabbing; }
    
    svg.tooth-svg {
      width: 100%;
      height: 100%;
      max-width: 800px;
      max-height: 800px;
      transition: transform 0.3s ease;
    }"""

new_css = """    /* SVG Container for Pan/Zoom */
    #svg-container {
      width: 100%;
      height: 100%;
      display: flex;
      justify-content: center;
      align-items: center;
      cursor: grab;
      perspective: 1200px;
    }
    #svg-container:active { cursor: grabbing; }
    
    svg.tooth-svg {
      width: 100%;
      height: 100%;
      max-width: 800px;
      max-height: 800px;
      transition: transform 0.1s ease-out;
      transform-style: preserve-3d;
    }"""

content = content.replace(old_css, new_css)

# 2. Add 3D pseudo layers CSS
pseudo_3d_css = """
    /* Pseudo 3D Layer Depth */
    #svg-alveolar { transform: translateZ(-30px); }
    #svg-ligament { transform: translateZ(-15px); }
    #svg-gingiva { transform: translateZ(-10px); }
    #svg-cementum { transform: translateZ(0px); }
    #svg-dentin { transform: translateZ(10px); }
    #svg-enamel { transform: translateZ(25px); }
    #svg-pulpa { transform: translateZ(15px); }
    #svg-cej { transform: translateZ(30px); }
    .label-group { transform: translateZ(50px); }
"""
content = content.replace("    /* Modal Deep Dive */", pseudo_3d_css + "\n    /* Modal Deep Dive */")


# 3. Update JavaScript logic
old_js_zoom = """    // Zoom Controls
    function zoomIn() { zoomLevel = Math.min(zoomLevel + 0.3, 3); applyZoom(); }
    function zoomOut() { zoomLevel = Math.max(zoomLevel - 0.3, 0.5); applyZoom(); }
    function resetZoom() { zoomLevel = 1; svg.style.transform = `scale(1) translate(0px, 0px)`; }
    function applyZoom() { svg.style.transform = `scale(${zoomLevel})`; }"""

new_js_zoom = """    // 3D Parallax Interaction
    let rotateX = 0;
    let rotateY = 0;

    svgContainer.addEventListener('mousemove', (e) => {
      const rect = svgContainer.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      const centerX = rect.width / 2;
      const centerY = rect.height / 2;
      
      // Calculate rotation (max 15 degrees)
      rotateX = ((y - centerY) / centerY) * -15; 
      rotateY = ((x - centerX) / centerX) * 15;
      
      applyTransform();
    });

    svgContainer.addEventListener('mouseleave', () => {
      rotateX = 0; 
      rotateY = 0;
      applyTransform();
    });

    function applyTransform() {
      // Apply scale and 3D rotations simultaneously
      svg.style.transform = `scale(${zoomLevel}) rotateX(${rotateX}deg) rotateY(${rotateY}deg)`;
    }

    // Zoom Controls
    function zoomIn() { zoomLevel = Math.min(zoomLevel + 0.3, 3); applyTransform(); }
    function zoomOut() { zoomLevel = Math.max(zoomLevel - 0.3, 0.5); applyTransform(); }
    function resetZoom() { zoomLevel = 1; rotateX = 0; rotateY = 0; applyTransform(); }"""

content = content.replace(old_js_zoom, new_js_zoom)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Added Pseudo 3D Effect")
