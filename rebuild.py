import os

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"
css_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\style.css"

# Remove style.css if exists
if os.path.exists(css_path):
    os.remove(css_path)

html_head = '''<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Inside The Tooth</title>
  <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg: #0f1117;
      --panel: #1a1d27;
      --panel-light: #24283b;
      --accent: #4f9cf9;
      --text-main: #ffffff;
      --text-sec: #8b9ab0;
      --border: #2d3345;
      
      --enamel: rgba(180, 220, 255, 0.6);
      --dentin: rgba(255, 220, 150, 0.6);
      --pulpa: rgba(255, 100, 100, 0.6);
      --cementum: rgba(150, 220, 150, 0.6);
      --bone: rgba(180, 150, 100, 0.6);
      --gingiva: rgba(255, 150, 180, 0.6);
      --ligament: rgba(255, 180, 100, 0.6);
    }
    
    * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Poppins', sans-serif; }
    
    body { background-color: var(--bg); color: var(--text-main); overflow: hidden; height: 100vh; display: flex; flex-direction: column; }
    
    /* Header */
    header {
      background-color: var(--panel);
      padding: 15px 25px;
      border-bottom: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      align-items: center;
      z-index: 10;
    }
    header h1 { font-size: 1.5rem; display: flex; align-items: center; gap: 10px; }
    header .subtitle { font-size: 0.85rem; color: var(--text-sec); }
    .badge { background: var(--accent); color: #fff; padding: 4px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; }
    
    /* Main Layout */
    #app-body {
      display: flex;
      flex: 1;
      overflow: hidden;
    }
    
    /* Left Panel */
    #left-panel {
      width: 35%;
      min-width: 350px;
      background-color: var(--panel);
      border-right: 1px solid var(--border);
      display: flex;
      flex-direction: column;
      z-index: 5;
    }
    
    .search-box {
      padding: 20px;
      border-bottom: 1px solid var(--border);
    }
    .search-box input {
      width: 100%;
      padding: 12px 15px;
      background-color: var(--bg);
      border: 1px solid var(--border);
      color: var(--text-main);
      border-radius: 8px;
      outline: none;
      transition: border 0.3s;
    }
    .search-box input:focus { border-color: var(--accent); }
    
    .nav-menu {
      flex: 1;
      overflow-y: auto;
      padding: 10px 0;
    }
    .nav-section { border-bottom: 1px solid var(--border); }
    .nav-header {
      padding: 15px 20px;
      color: var(--text-sec);
      font-size: 0.85rem;
      font-weight: 600;
      cursor: pointer;
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: var(--panel);
    }
    .nav-header:hover { color: var(--text-main); }
    .nav-items {
      max-height: 0;
      overflow: hidden;
      transition: max-height 0.3s ease;
      background: var(--bg);
    }
    .nav-items.open { max-height: 500px; }
    .nav-item {
      padding: 12px 20px 12px 30px;
      font-size: 0.95rem;
      cursor: pointer;
      display: flex;
      align-items: center;
      transition: all 0.2s;
    }
    .nav-item:hover { background-color: var(--panel-light); color: var(--accent); }
    .nav-item.active { background-color: var(--panel-light); border-left: 3px solid var(--accent); color: var(--accent); }
    
    /* Detail Card in Sidebar */
    #detail-card {
      padding: 20px;
      background: var(--panel-light);
      border-top: 1px solid var(--border);
      transform: translateY(100%);
      transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1);
      position: absolute;
      bottom: 0;
      width: 35%;
      min-width: 350px;
      box-shadow: 0 -5px 20px rgba(0,0,0,0.5);
    }
    #detail-card.active { transform: translateY(0); }
    .close-card { float: right; cursor: pointer; color: var(--text-sec); background: none; border: none; font-size: 1.5rem; }
    .close-card:hover { color: #fff; }
    
    .btn-primary {
      background: var(--accent);
      color: white;
      border: none;
      padding: 10px 20px;
      border-radius: 6px;
      cursor: pointer;
      width: 100%;
      font-weight: 600;
      margin-top: 15px;
      transition: background 0.2s;
    }
    .btn-primary:hover { background: #3a82db; }
    
    /* Right Panel (SVG) */
    #right-panel {
      width: 65%;
      flex-grow: 1;
      position: relative;
      background-color: var(--bg);
      overflow: hidden;
    }
    
    /* SVG Container for Pan/Zoom */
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
    }
    
    .tooth-zone {
      transition: all 0.3s ease;
      cursor: pointer;
    }
    .tooth-zone:hover {
      filter: brightness(1.3);
      stroke: #fff;
      stroke-width: 2px;
    }
    .tooth-zone.active {
      filter: brightness(1.5);
      stroke: var(--accent);
      stroke-width: 3px;
    }
    .tooth-zone.dimmed {
      opacity: 0.2;
    }
    
    /* Map Controls */
    .map-controls {
      position: absolute;
      right: 20px;
      bottom: 80px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    .ctrl-btn {
      background: var(--panel);
      border: 1px solid var(--border);
      color: white;
      width: 40px; height: 40px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 1.2rem;
      display: flex; align-items: center; justify-content: center;
    }
    .ctrl-btn:hover { background: var(--panel-light); }
    
    /* Layer Toggles */
    .layer-toggles {
      position: absolute;
      bottom: 20px;
      left: 50%;
      transform: translateX(-50%);
      display: flex;
      gap: 10px;
      background: var(--panel);
      padding: 10px;
      border-radius: 30px;
      border: 1px solid var(--border);
    }
    .toggle-btn {
      background: transparent;
      border: 1px solid var(--border);
      color: var(--text-sec);
      padding: 6px 15px;
      border-radius: 20px;
      cursor: pointer;
      font-size: 0.85rem;
      transition: all 0.2s;
    }
    .toggle-btn.active {
      background: var(--accent);
      color: white;
      border-color: var(--accent);
    }
    
    /* Modal Deep Dive */
    #deep-modal {
      position: fixed;
      top: 0; left: 0; width: 100vw; height: 100vh;
      background: rgba(0,0,0,0.8);
      backdrop-filter: blur(5px);
      z-index: 100;
      display: flex;
      justify-content: center;
      align-items: center;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.3s ease;
    }
    #deep-modal.active { opacity: 1; pointer-events: auto; }
    
    .modal-content {
      background: var(--panel);
      width: 90%;
      max-width: 900px;
      height: 85vh;
      border-radius: 12px;
      border: 1px solid var(--border);
      display: flex;
      flex-direction: column;
      transform: scale(0.95);
      transition: transform 0.3s ease;
    }
    #deep-modal.active .modal-content { transform: scale(1); }
    
    .modal-header {
      padding: 20px 30px;
      border-bottom: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .modal-tabs {
      display: flex;
      border-bottom: 1px solid var(--border);
      background: var(--panel-light);
    }
    .m-tab {
      padding: 15px 30px;
      cursor: pointer;
      color: var(--text-sec);
      border-bottom: 3px solid transparent;
    }
    .m-tab.active {
      color: var(--accent);
      border-bottom: 3px solid var(--accent);
      background: var(--panel);
    }
    .modal-body {
      padding: 30px;
      overflow-y: auto;
      flex: 1;
    }
    .m-content { display: none; animation: fadeIn 0.3s; }
    .m-content.active { display: block; }
    
    /* Quiz Overlay */
    .quiz-fab {
      position: fixed;
      right: 30px; top: 90px;
      background: linear-gradient(135deg, #f97316, #ea580c);
      color: white;
      padding: 12px 24px;
      border-radius: 30px;
      cursor: pointer;
      font-weight: bold;
      box-shadow: 0 4px 15px rgba(234, 88, 12, 0.4);
      z-index: 50;
    }
    
    /* Tooltip */
    #tooltip {
      position: fixed;
      background: var(--panel-light);
      border: 1px solid var(--border);
      padding: 8px 15px;
      border-radius: 6px;
      pointer-events: none;
      opacity: 0;
      transition: opacity 0.2s;
      z-index: 1000;
      font-size: 0.9rem;
      box-shadow: 0 5px 15px rgba(0,0,0,0.5);
    }
    
    /* Mini-map */
    #minimap {
      position: absolute;
      left: 20px; bottom: 80px;
      width: 120px; height: 120px;
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 8px;
      opacity: 0.8;
      display: flex; justify-content: center; align-items: center;
    }
    
    @keyframes fadeIn { from { opacity:0; } to { opacity:1; } }
    
    @media (max-width: 1024px) {
      #app-body { flex-direction: column; }
      #left-panel { width: 100%; min-height: 50vh; order: 2; }
      #right-panel { width: 100%; height: 50vh; order: 1; }
      #detail-card { width: 100%; }
      .layer-toggles { display: none; }
    }
  </style>
</head>
<body>
  <div id="app">
    <header>
      <div>
        <h1>🦷 Inside The Tooth</h1>
        <div class="subtitle">Eksplorasi Interaktif Struktur Gigi Manusia</div>
      </div>
      <div>
        <span class="badge">Basic Dental Sciences</span>
      </div>
    </header>
    
    <div id="app-body">
      <!-- Left Panel -->
      <aside id="left-panel">
        <div class="search-box">
          <input type="text" id="search-input" placeholder="Cari struktur (cth: Enamel, Dentin)...">
        </div>
        
        <div class="nav-menu">
          <div class="nav-section">
            <div class="nav-header" onclick="toggleNav(this)">ANATOMI MAKRO <span>▼</span></div>
            <div class="nav-items open">
              <div class="nav-item" data-id="mahkota">Mahkota (Crown)</div>
              <div class="nav-item" data-id="cej">Leher (Neck/CEJ)</div>
              <div class="nav-item" data-id="akar">Akar (Root)</div>
            </div>
          </div>
          <div class="nav-section">
            <div class="nav-header" onclick="toggleNav(this)">JARINGAN KERAS <span>▼</span></div>
            <div class="nav-items open">
              <div class="nav-item" data-id="enamel">Email (Enamel)</div>
              <div class="nav-item" data-id="dentin">Dentin</div>
              <div class="nav-item" data-id="cementum">Sementum</div>
            </div>
          </div>
          <div class="nav-section">
            <div class="nav-header" onclick="toggleNav(this)">JARINGAN LUNAK <span>▼</span></div>
            <div class="nav-items open">
              <div class="nav-item" data-id="pulpa">Pulpa</div>
              <div class="nav-item" data-id="gingiva">Gingiva</div>
            </div>
          </div>
          <div class="nav-section">
            <div class="nav-header" onclick="toggleNav(this)">JARINGAN PENDUKUNG <span>▼</span></div>
            <div class="nav-items open">
              <div class="nav-item" data-id="ligament">Ligamentum Periodontal</div>
              <div class="nav-item" data-id="alveolar">Tulang Alveolar</div>
            </div>
          </div>
        </div>
      </aside>
      
      <!-- Right Panel -->
      <main id="right-panel">
        <div id="svg-container">
          <svg class="tooth-svg" viewBox="0 0 1000 1200" xmlns="http://www.w3.org/2000/svg">
            <!-- Background / Bone -->
            <path id="svg-alveolar" class="tooth-zone" fill="var(--bone)" d="M 100 600 L 400 600 L 400 1100 Q 500 1150 600 1100 L 600 600 L 900 600 L 900 1200 L 100 1200 Z" stroke="rgba(255,255,255,0.1)" />
            
            <!-- Periodontal Ligament -->
            <path id="svg-ligament" class="tooth-zone" fill="var(--ligament)" d="M 400 600 L 420 600 L 420 1080 Q 500 1120 580 1080 L 580 600 L 600 600 L 600 1100 Q 500 1150 400 1100 Z" />
            
            <!-- Gingiva -->
            <path id="svg-gingiva" class="tooth-zone" fill="var(--gingiva)" d="M 100 500 Q 250 500 400 580 L 400 600 L 100 600 Z M 900 500 Q 750 500 600 580 L 600 600 L 900 600 Z" />
            
            <!-- Cementum -->
            <path id="svg-cementum" class="tooth-zone" fill="none" stroke="var(--cementum)" stroke-width="10" stroke-linecap="round" d="M 420 600 L 420 1080 Q 500 1120 580 1080 L 580 600" />
            
            <!-- Dentin (Main Body) -->
            <path id="svg-dentin" class="tooth-zone" fill="var(--dentin)" d="M 420 600 C 400 400, 350 300, 450 250 C 500 220, 550 220, 550 250 C 650 300, 600 400, 580 600 L 580 1080 Q 500 1120 420 1080 Z" stroke="rgba(255,255,255,0.2)" />
            
            <!-- Enamel (Crown Cover) -->
            <path id="svg-enamel" class="tooth-zone" fill="var(--enamel)" d="M 390 580 C 350 400, 320 200, 450 150 C 500 130, 550 130, 550 150 C 680 200, 650 400, 610 580 C 550 620, 450 620, 390 580 Z M 420 600 C 400 400, 350 300, 450 250 C 500 220, 550 220, 550 250 C 650 300, 600 400, 580 600 C 550 620, 450 620, 420 600 Z" fill-rule="evenodd" stroke="rgba(255,255,255,0.4)" />
            
            <!-- CEJ Line -->
            <path id="svg-cej" class="tooth-zone" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="8,8" d="M 380 580 Q 500 630 620 580" />
            
            <!-- Pulp Chamber & Root Canal -->
            <path id="svg-pulpa" class="tooth-zone" fill="var(--pulpa)" d="M 460 600 C 440 450, 420 350, 460 330 C 500 310, 500 310, 540 330 C 580 350, 560 450, 540 600 L 510 1090 Q 500 1100 490 1090 Z" />
          </svg>
        </div>
        
        <div id="minimap">
          <svg viewBox="0 0 1000 1200" style="width:100%; height:100%;">
            <use href="#svg-dentin" fill="var(--dentin)"/>
            <use href="#svg-enamel" fill="var(--enamel)"/>
          </svg>
        </div>
        
        <div class="map-controls">
          <button class="ctrl-btn" onclick="zoomIn()">+</button>
          <button class="ctrl-btn" onclick="zoomOut()">-</button>
          <button class="ctrl-btn" onclick="resetZoom()" style="font-size: 0.9rem;">↺</button>
        </div>
        
        <div class="layer-toggles">
          <button class="toggle-btn active" data-layer="all">Semua</button>
          <button class="toggle-btn" data-layer="enamel">Email</button>
          <button class="toggle-btn" data-layer="dentin">Dentin</button>
          <button class="toggle-btn" data-layer="pulpa">Pulpa</button>
        </div>
      </main>
      
      <!-- Detail Card (Slides up in left panel) -->
      <div id="detail-card">
        <button class="close-card" onclick="closeCard()">×</button>
        <p style="color:var(--accent); font-size:0.8rem; font-weight:bold; letter-spacing:1px;" id="card-origin">EKTODERM</p>
        <h2 id="card-title" style="margin: 5px 0 15px 0;">Email (Enamel)</h2>
        
        <div style="margin-bottom: 15px;">
          <div style="display:flex; justify-content:space-between; font-size:0.85rem; margin-bottom:5px;">
            <span>Inorganik</span><span id="card-inorg">96%</span>
          </div>
          <div style="background:var(--border); height:6px; border-radius:3px; overflow:hidden;">
            <div id="bar-inorg" style="width:96%; background:var(--accent); height:100%;"></div>
          </div>
        </div>
        
        <p id="card-desc" style="font-size:0.9rem; color:var(--text-sec); line-height:1.5;">Jaringan aseluler yang termineralisasi melingkupi mahkota anatomis.</p>
        
        <button class="btn-primary" onclick="openModal()">Pelajari Lebih Lanjut</button>
      </div>
      
    </div>
  </div>
  
  <div class="quiz-fab" onclick="openQuiz()">📝 Kuis Interaktif</div>
  <div id="tooltip">Label Name</div>
  
  <!-- Deep Dive Modal -->
  <div id="deep-modal">
    <div class="modal-content">
      <div class="modal-header">
        <h2 id="modal-title">Email (Enamel)</h2>
        <button class="close-card" onclick="closeModal()">×</button>
      </div>
      <div class="modal-tabs">
        <div class="m-tab active" data-mtab="m-overview">Overview</div>
        <div class="m-tab" data-mtab="m-komposisi">Komposisi</div>
        <div class="m-tab" data-mtab="m-struktur">Struktur</div>
        <div class="m-tab" data-mtab="m-klinis">Klinis/Fungsi</div>
      </div>
      <div class="modal-body">
        <div class="m-content active" id="m-overview"></div>
        <div class="m-content" id="m-komposisi"></div>
        <div class="m-content" id="m-struktur"></div>
        <div class="m-content" id="m-klinis"></div>
      </div>
    </div>
  </div>

  <script>
    // TOOTH DATA STRUCTURE
    const TOOTH_DATA = {
      enamel: {
        id: "enamel", nameID: "Email", nameEN: "Enamel", origin: "Ektoderm (Ameloblas)",
        composition: { inorganic: 96, organic: 2, water: 4 },
        desc: "Jaringan aseluler yang termineralisasi melingkupi mahkota anatomis. Merupakan jaringan terkeras dalam tubuh manusia.",
        overview: "Lapisan terluar mahkota gigi. Ketebalan bervariasi: paling tebal di ujung cusp/incisal (hingga 2.5mm) dan menipis di area semento-enamel junction (CEJ).",
        struktur: ["Enamel Rods/Prisms: 5-12 juta per gigi, diameter 4-8µm", "Striae of Retzius: Garis pertumbuhan inkremental", "Perikymata: Manifestasi eksternal striae of retzius", "Hunter-Schreger Bands: Pola pita gelap terang", "Gnarled Enamel: Rods yang berjalin kompleks"],
        klinis: "Karies gigi sering bermula di Pit & Fissure (celah sempit di oklusal). Warna email bervariasi dari kekuningan (termineralisasi baik) hingga abu-abu."
      },
      dentin: {
        id: "dentin", nameID: "Dentin", nameEN: "Dentin", origin: "Mesenkim (Odontoblas)",
        composition: { inorganic: 70, organic: 20, water: 10 },
        desc: "Jaringan penyusun utama gigi yang berada di bawah email dan sementum.",
        overview: "Sangat permeabel karena mengandung tubulus dentin (30.000/mm²). Dibentuk secara terus menerus sepanjang hidup.",
        struktur: ["Mantle Dentin: Lapisan terluar", "Circumpulpal Dentin: Lapisan utama", "Dentin Primer: Terbentuk sblm erupsi", "Dentin Sekunder: Fisiologis setelah erupsi", "Dentin Tersier (Reparatif): Respons terhadap trauma"],
        klinis: "Teori Hidrodinamik Sensitivitas: Pergerakan cairan di dalam tubulus dentin memicu respons saraf pada pulpa saat terkena rangsang dingin/panas."
      },
      pulpa: {
        id: "pulpa", nameID: "Pulpa", nameEN: "Dental Pulp", origin: "Mesenkim",
        composition: { inorganic: 0, organic: 25, water: 75 },
        desc: "Jaringan lunak di tengah gigi yang berisi pembuluh darah dan saraf.",
        overview: "Lapisan dari luar ke dalam: Lapisan Odontoblas, Cell-free zone of Weil, Cell-rich zone of Hölh, dan Pulp Core.",
        struktur: ["Pulp Chamber (Kamar Pulpa)", "Pulp Horns (Tanduk Pulpa)", "Root Canal (Saluran Akar)", "Apical Foramen"],
        klinis: "Fungsi utama: Formatif (membentuk dentin), Nutritif, Protektif, Defensif (imun), Sensatif (saraf A-delta dan C)."
      },
      cementum: {
        id: "cementum", nameID: "Sementum", nameEN: "Cementum", origin: "Mesenkim (Sementoblas)",
        composition: { inorganic: 45, organic: 50, water: 5 },
        desc: "Lapisan jaringan keras tipis yang menutupi akar gigi.",
        overview: "Fungsi utama adalah memberikan tempat perlekatan bagi serat kolagen Ligamentum Periodontal (Serat Sharpey).",
        struktur: ["Sementum Aseluler (Primer): Di 1/3 servikal", "Sementum Seluler (Sekunder): Di 1/3 apikal", "Serat Sharpey"],
        klinis: "Dapat terus terbentuk sepanjang hidup untuk mengkompensasi keausan oklusal."
      },
      ligament: {
        id: "ligament", nameID: "Ligamentum Periodontal", nameEN: "PDL", origin: "Mesenkim",
        composition: { inorganic: 0, organic: 40, water: 60 },
        desc: "Jaringan ikat khusus yang menghubungkan akar gigi ke tulang alveolar.",
        overview: "Bertindak sebagai 'shock absorber' (peredam kejut) saat mengunyah.",
        struktur: ["Serat Oblique (terbanyak)", "Serat Horizontal", "Serat Apikal", "Serat Transseptal"],
        klinis: "Mendeteksi tekanan saat mengunyah berkat ujung saraf propioseptif."
      },
      alveolar: {
        id: "alveolar", nameID: "Tulang Alveolar", nameEN: "Alveolar Bone", origin: "Mesenkim",
        composition: { inorganic: 65, organic: 25, water: 10 },
        desc: "Bagian dari tulang rahang yang mengelilingi dan menopang akar gigi.",
        overview: "Struktur yang sangat dinamis, dapat mengalami resorpsi (hilang) jika gigi dicabut.",
        struktur: ["Cribriform plate (Lamina Dura)", "Spongy Bone (Trabecular)", "Cortical Plate"],
        klinis: "Tampak sebagai garis radio-opak putih (Lamina Dura) pada foto Rontgen X-Ray."
      },
      gingiva: {
        id: "gingiva", nameID: "Gingiva (Gusi)", nameEN: "Gingiva", origin: "Ektoderm & Mesenkim",
        composition: { inorganic: 0, organic: 30, water: 70 },
        desc: "Jaringan mukosa yang menutupi tulang rahang dan mengelilingi leher gigi.",
        overview: "Gingiva sehat berwarna merah muda (coral pink), tidak berdarah saat sikat gigi.",
        struktur: ["Marginal Gingiva (Free gingiva)", "Attached Gingiva", "Interdental Papilla"],
        klinis: "Gingivitis: Peradangan gusi akibat plak."
      },
      mahkota: {
        id: "mahkota", nameID: "Mahkota (Crown)", nameEN: "Crown", origin: "-", composition: { inorganic: 0, organic: 0, water: 0 },
        desc: "Bagian gigi yang terlihat di rongga mulut, dilapisi email.",
        overview: "Terdiri dari email di luar, dentin di tengah, dan ruang pulpa di dalam.",
        struktur: ["Cusp (Tonjolan)", "Fossa (Cekungan)", "Groove"], klinis: "-"
      },
      akar: {
        id: "akar", nameID: "Akar (Root)", nameEN: "Root", origin: "-", composition: { inorganic: 0, organic: 0, water: 0 },
        desc: "Bagian gigi yang tertanam dalam tulang.",
        overview: "Dilapisi sementum.",
        struktur: ["Apex (Ujung Akar)", "Bifurkasi (Cabang)"], klinis: "-"
      },
      cej: {
        id: "cej", nameID: "Cementoenamel Junction", nameEN: "CEJ", origin: "-", composition: { inorganic: 0, organic: 0, water: 0 },
        desc: "Garis batas bertemunya email dan sementum.",
        overview: "Sering menjadi area sensitif jika gusi turun (resesi).",
        struktur: [], klinis: "Hipersensitivitas Dentin."
      }
    };

    // UI LOGIC
    let currentId = null;
    let zoomLevel = 1;
    const svgContainer = document.querySelector('#svg-container');
    const svg = document.querySelector('.tooth-svg');
    const tooltip = document.getElementById('tooltip');

    function toggleNav(el) {
      const items = el.nextElementSibling;
      items.classList.toggle('open');
      el.querySelector('span').textContent = items.classList.contains('open') ? '▼' : '▶';
    }

    // SVG Interactions
    document.querySelectorAll('.tooth-zone').forEach(zone => {
      zone.addEventListener('mouseenter', (e) => {
        const id = zone.id.replace('svg-', '');
        if(TOOTH_DATA[id]) {
          tooltip.textContent = TOOTH_DATA[id].nameID;
          tooltip.style.opacity = 1;
        }
      });
      zone.addEventListener('mousemove', (e) => {
        tooltip.style.left = (e.clientX + 15) + 'px';
        tooltip.style.top = (e.clientY + 15) + 'px';
      });
      zone.addEventListener('mouseleave', () => tooltip.style.opacity = 0);
      zone.addEventListener('click', () => selectStructure(zone.id.replace('svg-', '')));
    });

    // Nav Interactions
    document.querySelectorAll('.nav-item').forEach(item => {
      item.addEventListener('click', () => selectStructure(item.getAttribute('data-id')));
    });

    function selectStructure(id) {
      if(!TOOTH_DATA[id]) return;
      currentId = id;
      
      // Update UI selection
      document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));
      const navItem = document.querySelector(.nav-item[data-id=""]);
      if(navItem) navItem.classList.add('active');
      
      document.querySelectorAll('.tooth-zone').forEach(z => {
        z.classList.remove('active');
        z.classList.add('dimmed');
      });
      const svgEl = document.getElementById('svg-' + id);
      if(svgEl) {
        svgEl.classList.add('active');
        svgEl.classList.remove('dimmed');
      }

      // Populate Card
      const data = TOOTH_DATA[id];
      document.getElementById('card-origin').textContent = data.origin.toUpperCase();
      document.getElementById('card-title').textContent = ${data.nameID} ();
      document.getElementById('card-desc').textContent = data.desc;
      document.getElementById('card-inorg').textContent = data.composition.inorganic + '%';
      document.getElementById('bar-inorg').style.width = data.composition.inorganic + '%';
      
      document.getElementById('detail-card').classList.add('active');
    }

    function closeCard() {
      document.getElementById('detail-card').classList.remove('active');
      document.querySelectorAll('.tooth-zone').forEach(z => z.classList.remove('dimmed', 'active'));
      document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));
    }

    // Modal Logic
    function openModal() {
      if(!currentId) return;
      const data = TOOTH_DATA[currentId];
      document.getElementById('modal-title').textContent = data.nameID;
      
      document.getElementById('m-overview').innerHTML = <h3>Definisi & Gambaran Umum</h3><p></p>;
      
      document.getElementById('m-komposisi').innerHTML = 
        <h3>Komposisi Jaringan</h3>
        <div style="margin-top:20px;">
          <p><strong>Inorganik (Mineral):</strong> %</p>
          <div style="width:100%; background:#333; height:15px; border-radius:10px; margin:5px 0 15px;"><div style="width:%; background:var(--accent); height:100%; border-radius:10px;"></div></div>
          
          <p><strong>Organik:</strong> %</p>
          <div style="width:100%; background:#333; height:15px; border-radius:10px; margin:5px 0 15px;"><div style="width:%; background:#10b981; height:100%; border-radius:10px;"></div></div>
          
          <p><strong>Air:</strong> %</p>
          <div style="width:100%; background:#333; height:15px; border-radius:10px; margin:5px 0 15px;"><div style="width:%; background:#3b82f6; height:100%; border-radius:10px;"></div></div>
        </div>
      ;
      
      const strukturHtml = data.struktur.map(s => <li></li>).join('');
      document.getElementById('m-struktur').innerHTML = <h3>Struktur Mikroskopis</h3><ul style="padding-left:20px; line-height:1.8;"></ul>;
      
      document.getElementById('m-klinis').innerHTML = <h3>Aplikasi Klinis</h3><p></p>;
      
      document.getElementById('deep-modal').classList.add('active');
    }
    
    function closeModal() {
      document.getElementById('deep-modal').classList.remove('active');
    }
    
    // Modal Tabs
    document.querySelectorAll('.m-tab').forEach(tab => {
      tab.addEventListener('click', () => {
        document.querySelectorAll('.m-tab').forEach(t => t.classList.remove('active'));
        document.querySelectorAll('.m-content').forEach(c => c.classList.remove('active'));
        tab.classList.add('active');
        document.getElementById(tab.getAttribute('data-mtab')).classList.add('active');
      });
    });

    // Zoom Controls
    function zoomIn() { zoomLevel = Math.min(zoomLevel + 0.3, 3); applyZoom(); }
    function zoomOut() { zoomLevel = Math.max(zoomLevel - 0.3, 0.5); applyZoom(); }
    function resetZoom() { zoomLevel = 1; svg.style.transform = scale(1) translate(0px, 0px); }
    function applyZoom() { svg.style.transform = scale(); }

    // Search
    document.getElementById('search-input').addEventListener('input', (e) => {
      const query = e.target.value.toLowerCase();
      document.querySelectorAll('.nav-item').forEach(item => {
        const text = item.textContent.toLowerCase();
        item.style.display = text.includes(query) ? 'block' : 'none';
      });
    });

    // Layer Toggles
    document.querySelectorAll('.toggle-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('.toggle-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const layer = btn.getAttribute('data-layer');
        if(layer === 'all') {
          document.querySelectorAll('.tooth-zone').forEach(z => { z.style.opacity = 1; z.classList.remove('dimmed'); });
        } else {
          document.querySelectorAll('.tooth-zone').forEach(z => {
            z.style.opacity = z.id === svg- ? 1 : 0.1;
          });
        }
      });
    });

    function openQuiz() { alert("Fitur kuis dalam pengembangan (Phase 6)!"); }

  </script>
</body>
</html>
'''

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html_head)

print("V2 Created Successfully")
