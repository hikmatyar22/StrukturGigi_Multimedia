import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update CSS
css_old = """    /* Floating Info Card */
    #detail-card {
      position: absolute; right: 40px; top: 50%; width: 450px;
      background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(25px);
      border: 1px solid rgba(255,255,255,0.6); border-radius: 20px;
      padding: 35px; box-shadow: 0 20px 40px rgba(0,0,0,0.1), 0 1px 3px rgba(0,0,0,0.05);
      z-index: 30; opacity: 0; pointer-events: none;
      transform: translateY(calc(-50% - 20px)) scale(0.95); transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
    }
    #detail-card.active { opacity: 1; pointer-events: auto; transform: translateY(-50%) scale(1); }
    
    .close-card { position: absolute; top: 20px; right: 20px; cursor: pointer; color: var(--text-sec); background: #f1f5f9; border: none; width: 30px; height: 30px; border-radius: 50%; font-size: 1.2rem; display: flex; align-items: center; justify-content: center; transition: all 0.2s; }
    .close-card:hover { background: #e2e8f0; color: #000; }
    
    .btn-primary { background: linear-gradient(135deg, var(--accent), #3b82f6); color: white; border: none; padding: 12px 24px; border-radius: 10px; cursor: pointer; width: 100%; font-weight: 600; font-size: 1rem; margin-top: 20px; transition: all 0.3s; box-shadow: 0 10px 20px rgba(37,99,235,0.2); }
    .btn-primary:hover { transform: translateY(-2px); box-shadow: 0 15px 25px rgba(37,99,235,0.3); }"""

css_new = """    /* Floating Info Card */
    #detail-card {
      position: absolute; right: 40px; top: 50%; width: 450px; max-height: 85vh; overflow-y: auto;
      background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(25px);
      border: 1px solid rgba(255,255,255,0.6); border-radius: 20px;
      padding: 35px; box-shadow: 0 20px 40px rgba(0,0,0,0.1), 0 1px 3px rgba(0,0,0,0.05);
      z-index: 30; opacity: 0; pointer-events: none;
      transform: translateY(calc(-50% - 20px)) scale(0.95); transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
    }
    #detail-card::-webkit-scrollbar { width: 6px; }
    #detail-card::-webkit-scrollbar-track { background: transparent; }
    #detail-card::-webkit-scrollbar-thumb { background: rgba(0,0,0,0.15); border-radius: 10px; }
    #detail-card.active { opacity: 1; pointer-events: auto; transform: translateY(-50%) scale(1); }
    
    .close-card { position: absolute; top: 20px; right: 20px; cursor: pointer; color: var(--text-sec); background: #f1f5f9; border: none; width: 30px; height: 30px; border-radius: 50%; font-size: 1.2rem; display: flex; align-items: center; justify-content: center; transition: all 0.2s; }
    .close-card:hover { background: #e2e8f0; color: #000; }
    
    .btn-primary { background: linear-gradient(135deg, var(--accent), #3b82f6); color: white; border: none; padding: 12px 24px; border-radius: 10px; cursor: pointer; width: 100%; font-weight: 600; font-size: 1rem; transition: all 0.3s; box-shadow: 0 10px 20px rgba(37,99,235,0.2); }
    .btn-primary:hover { transform: translateY(-2px); box-shadow: 0 15px 25px rgba(37,99,235,0.3); }"""

content = content.replace(css_old, css_new)

# 2. Update HTML of #detail-card
html_old = """      <!-- Detail Card (Floating Info) -->
      <div id="detail-card">
        <button class="close-card" onclick="closeCard()">×</button>
        <p style="color:var(--accent); font-size:0.85rem; font-weight:700; letter-spacing:1px; text-transform:uppercase;" id="card-origin">EKTODERM</p>
        <h2 id="card-title" style="margin: 5px 0 15px 0; font-size: 1.6rem; color: #0f172a;">Email (Enamel)</h2>
        
        <div style="margin-bottom: 20px;">
          <div style="display:flex; justify-content:space-between; font-size:0.9rem; margin-bottom:8px; font-weight:500; color:#475569;">
            <span>Inorganik (Mineral)</span><span id="card-inorg" style="color:var(--accent); font-weight:700;">96%</span>
          </div>
          <div style="background:#e2e8f0; height:8px; border-radius:4px; overflow:hidden;">
            <div id="bar-inorg" style="width:96%; background:linear-gradient(90deg, #3b82f6, #2563eb); height:100%; transition: width 0.5s cubic-bezier(0.4, 0, 0.2, 1);"></div>
          </div>
        </div>
        
        <p id="card-desc" style="font-size:0.95rem; color:#475569; line-height:1.6; margin-bottom: 5px;">Jaringan aseluler yang termineralisasi melingkupi mahkota anatomis.</p>
        
        <button class="btn-primary" onclick="openModal()">Pelajari Secara Mendalam →</button>
      </div>"""

html_new = """      <!-- Detail Card (Floating Info) -->
      <div id="detail-card">
        <button class="close-card" onclick="closeCard()">×</button>
        <p style="color:var(--accent); font-size:0.85rem; font-weight:700; letter-spacing:1px; text-transform:uppercase;" id="card-origin">EKTODERM</p>
        <h2 id="card-title" style="margin: 5px 0 15px 0; font-size: 1.6rem; color: #0f172a;">Email (Enamel)</h2>
        <div id="card-full-content" style="margin-top: 20px;">
          <!-- Content injected here -->
        </div>
      </div>"""

content = content.replace(html_old, html_new)

# 3. Remove Deep Dive Modal HTML
content = re.sub(r'<!-- Deep Dive Modal -->.*?</div>\s*</div>\s*</div>', '', content, flags=re.DOTALL)

# 4. Remove Modal JS functions
js_modal_regex = r'// Modal Logic.*?// Search'
content = re.sub(js_modal_regex, '// Search', content, flags=re.DOTALL)

# 5. Update selectStructure to populate card-full-content
js_populate_old = """      // Populate Card
      const data = TOOTH_DATA[id];
      document.getElementById('card-origin').textContent = data.origin.toUpperCase();
      document.getElementById('card-title').textContent = `${data.nameID} (${data.nameEN})`;
      document.getElementById('card-desc').textContent = data.desc;
      document.getElementById('card-inorg').textContent = data.composition.inorganic + '%';
      
      // Reset width for animation
      const bar = document.getElementById('bar-inorg');
      bar.style.width = '0%';
      setTimeout(() => bar.style.width = data.composition.inorganic + '%', 50);
      
      document.getElementById('detail-card').classList.add('active');
      document.getElementById('svg-container').classList.add('shifted');"""

js_populate_new = """      // Populate Card
      const data = TOOTH_DATA[id];
      document.getElementById('card-origin').textContent = data.origin.toUpperCase();
      document.getElementById('card-title').textContent = `${data.nameID} (${data.nameEN})`;
      
      let html = `<p style="font-size:1.05rem; color:#334155; line-height:1.6; margin-bottom: 20px;">${data.desc}</p>`;
      
      if(data.composition && (data.composition.inorganic > 0 || data.composition.organic > 0 || data.composition.water > 0)) {
        html += `<h3 style="color:#1e293b; margin-bottom:15px; font-size:1.1rem; border-top: 1px solid #e2e8f0; padding-top: 15px;">Komposisi Mineral</h3>`;
        html += `<div style="margin-bottom:20px;">
          <div style="display:flex; justify-content:space-between; margin-bottom:6px; font-size:0.9rem; font-weight:600; color:#475569;"><span>Inorganik (Mineral)</span><span style="color:#2563eb;">${data.composition.inorganic}%</span></div>
          <div style="width:100%; background:#e2e8f0; height:8px; border-radius:4px; margin-bottom:15px;"><div style="width:${data.composition.inorganic}%; background:linear-gradient(90deg, #3b82f6, #2563eb); height:100%; border-radius:4px;"></div></div>
          
          <div style="display:flex; justify-content:space-between; margin-bottom:6px; font-size:0.9rem; font-weight:600; color:#475569;"><span>Organik</span><span style="color:#10b981;">${data.composition.organic}%</span></div>
          <div style="width:100%; background:#e2e8f0; height:8px; border-radius:4px; margin-bottom:15px;"><div style="width:${data.composition.organic}%; background:linear-gradient(90deg, #10b981, #059669); height:100%; border-radius:4px;"></div></div>
          
          <div style="display:flex; justify-content:space-between; margin-bottom:6px; font-size:0.9rem; font-weight:600; color:#475569;"><span>Air</span><span style="color:#0ea5e9;">${data.composition.water}%</span></div>
          <div style="width:100%; background:#e2e8f0; height:8px; border-radius:4px; margin-bottom:15px;"><div style="width:${data.composition.water}%; background:linear-gradient(90deg, #0ea5e9, #0284c7); height:100%; border-radius:4px;"></div></div>
        </div>`;
      }
      
      html += `<h3 style="color:#1e293b; margin-bottom:10px; font-size:1.1rem; border-top: 1px solid #e2e8f0; padding-top: 15px;">Gambaran Umum</h3>
               <p style="color:#475569; line-height:1.6; font-size:0.95rem; margin-bottom: 20px;">${data.overview}</p>`;
      
      if(data.struktur && data.struktur.length > 0) {
        const strList = data.struktur.map(s => `<li style="margin-bottom:6px;">${s}</li>`).join('');
        html += `<h3 style="color:#1e293b; margin-bottom:10px; font-size:1.1rem; border-top: 1px solid #e2e8f0; padding-top: 15px;">Struktur Mikro</h3>
                 <ul style="padding-left:20px; line-height:1.6; color:#475569; font-size:0.95rem; margin-bottom: 20px;">${strList}</ul>`;
      }
      
      if(data.klinis && data.klinis !== "-") {
        html += `<h3 style="color:#1e293b; margin-bottom:10px; font-size:1.1rem; border-top: 1px solid #e2e8f0; padding-top: 15px;">Aplikasi Klinis</h3>
                 <div style="background:#f1f5f9; padding:15px; border-radius:10px; border-left:4px solid #2563eb;">
                   <p style="color:#334155; line-height:1.6; font-size:0.95rem;">${data.klinis}</p>
                 </div>`;
      }
      
      document.getElementById('card-full-content').innerHTML = html;
      
      document.getElementById('detail-card').classList.add('active');
      document.getElementById('svg-container').classList.add('shifted');
      // Scroll to top when opening a new one
      document.getElementById('detail-card').scrollTop = 0;"""

content = content.replace(js_populate_old, js_populate_new)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated UI logic to display all info in the side card directly.")
