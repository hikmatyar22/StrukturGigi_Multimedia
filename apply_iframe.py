import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

new_iframe = """
          <iframe 
            id="biodigital-iframe"
            width="100%" 
            height="100%" 
            src="https://human.biodigital.com/widget/?be=2W7q&background.colors=255,255,255,1,51,64,77,1&initial.hand-hint=true&ui-info=true&ui-fullscreen=true&ui-center=false&ui-dissect=true&ui-zoom=true&ui-help=true&ui-tools-display=primary" 
            frameborder="0" 
            allowfullscreen>
          </iframe>
"""

# Replace the entire <svg class="tooth-svg"> block (which includes the image map currently)
content = re.sub(r'<svg class="tooth-svg".*?</svg>', new_iframe, content, flags=re.DOTALL)

# Since we don't need the custom mousemove 3D logic anymore (iframe handles rotation), let's remove it
old_js_zoom = """    // 3D Parallax Interaction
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

content = content.replace(old_js_zoom, "")

# We should also remove the custom zoom buttons HTML since BioDigital has its own controls
content = re.sub(r'<div class="map-controls">.*?</div>', '', content, flags=re.DOTALL)
content = re.sub(r'<div class="layer-toggles">.*?</div>', '', content, flags=re.DOTALL)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Embedded 3D Iframe")
