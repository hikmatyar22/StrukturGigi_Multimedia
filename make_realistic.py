import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

realistic_svg = """<defs>
              <!-- Ultra-Realistic Gradients -->
              <linearGradient id="grad-enamel" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#ffffff" />
                <stop offset="40%" stop-color="#f8fafc" />
                <stop offset="80%" stop-color="#e2e8f0" />
                <stop offset="100%" stop-color="#cbd5e1" />
              </linearGradient>
              
              <linearGradient id="grad-enamel-highlight" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" stop-color="rgba(255,255,255,0.9)" />
                <stop offset="100%" stop-color="rgba(255,255,255,0.0)" />
              </linearGradient>

              <radialGradient id="grad-dentin" cx="50%" cy="40%" r="60%">
                <stop offset="0%" stop-color="#fffbeb" />
                <stop offset="40%" stop-color="#fef3c7" />
                <stop offset="80%" stop-color="#fde68a" />
                <stop offset="100%" stop-color="#d97706" />
              </radialGradient>

              <radialGradient id="grad-pulpa" cx="50%" cy="45%" r="60%">
                <stop offset="0%" stop-color="#fca5a5" />
                <stop offset="30%" stop-color="#ef4444" />
                <stop offset="80%" stop-color="#b91c1c" />
                <stop offset="100%" stop-color="#7f1d1d" />
              </radialGradient>
              
              <!-- Arteries in Pulp -->
              <linearGradient id="grad-vein" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" stop-color="#3b82f6" />
                <stop offset="100%" stop-color="#1d4ed8" />
              </linearGradient>

              <radialGradient id="grad-bone" cx="50%" cy="100%" r="90%">
                <stop offset="0%" stop-color="#f3f4f6" />
                <stop offset="50%" stop-color="#e5e7eb" />
                <stop offset="100%" stop-color="#9ca3af" />
              </radialGradient>

              <linearGradient id="grad-gingiva" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" stop-color="#fca5a5" />
                <stop offset="40%" stop-color="#f87171" />
                <stop offset="100%" stop-color="#dc2626" />
              </linearGradient>

              <linearGradient id="grad-ligament" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" stop-color="#fcd34d" />
                <stop offset="50%" stop-color="#f59e0b" />
                <stop offset="100%" stop-color="#d97706" />
              </linearGradient>

              <!-- SVG Filters for Realism -->
              <filter id="shadow-inner" x="-20%" y="-20%" width="140%" height="140%">
                <feGaussianBlur in="SourceAlpha" stdDeviation="8" result="blur"/>
                <feComposite in2="SourceAlpha" operator="arithmetic" k2="-1" k3="1" result="shadowDiff"/>
                <feFlood flood-color="rgba(0,0,0,0.5)"/>
                <feComposite in2="shadowDiff" operator="in"/>
                <feComposite in2="SourceGraphic" operator="over"/>
              </filter>
              
              <filter id="glow-pulp" x="-20%" y="-20%" width="140%" height="140%">
                <feGaussianBlur stdDeviation="5" result="blur" />
                <feComposite in="SourceGraphic" in2="blur" operator="over"/>
              </filter>
              
              <filter id="enamel-blur">
                <feGaussianBlur stdDeviation="3" />
              </filter>
            </defs>

            <!-- Background / Bone -->
            <path id="svg-alveolar" class="tooth-zone" fill="url(#grad-bone)" filter="url(#shadow-inner)"
                  d="M 100 600 L 350 600 C 350 600, 350 800, 380 1050 C 400 1150, 480 1150, 500 1000 C 500 900, 540 900, 540 1000 C 560 1150, 640 1150, 660 1050 C 690 800, 690 600, 690 600 L 900 600 L 900 1200 L 100 1200 Z" 
                  stroke="#9ca3af" stroke-width="2"/>
            
            <!-- Periodontal Ligament -->
            <path id="svg-ligament" class="tooth-zone" fill="url(#grad-ligament)" filter="url(#shadow-inner)"
                  d="M 360 600 C 360 800, 390 1060, 410 1090 C 460 1150, 490 1050, 500 950 C 510 850, 530 850, 540 950 C 550 1050, 580 1150, 630 1090 C 650 1060, 680 800, 680 600 L 660 600 C 660 800, 635 1040, 620 1050 C 580 1100, 560 1000, 550 900 C 530 780, 510 780, 490 900 C 480 1000, 460 1100, 420 1050 C 405 1040, 380 800, 380 600 Z" />
            
            <!-- Gingiva -->
            <path id="svg-gingiva" class="tooth-zone" fill="url(#grad-gingiva)" filter="url(#shadow-inner)"
                  d="M 100 450 C 250 450, 350 550, 380 500 C 450 580, 550 580, 620 500 C 650 550, 750 450, 900 450 L 900 600 L 100 600 Z" />
            
            <!-- Cementum -->
            <path id="svg-cementum" class="tooth-zone" fill="none" stroke="#fcd34d" stroke-width="12" stroke-linecap="round"
                  d="M 380 500 C 420 700, 380 900, 400 1050 C 415 1100, 460 1100, 480 1000 C 500 850, 510 850, 520 850 C 530 850, 540 850, 560 1000 C 580 1100, 625 1100, 640 1050 C 660 900, 620 700, 620 500" />
            
            <!-- Dentin -->
            <path id="svg-dentin" class="tooth-zone" fill="url(#grad-dentin)" filter="url(#shadow-inner)"
                  d="M 380 500 C 380 350, 420 280, 460 300 C 500 320, 540 320, 580 300 C 620 280, 620 350, 620 500 C 620 700, 660 900, 640 1050 C 625 1100, 580 1100, 560 1000 C 540 850, 530 850, 520 850 C 510 850, 500 850, 480 1000 C 460 1100, 415 1100, 400 1050 C 380 900, 420 700, 380 500 Z" 
                  stroke="#d97706" stroke-width="2" />
            
            <!-- Enamel -->
            <g id="svg-enamel" class="tooth-zone">
              <path fill="url(#grad-enamel)" filter="url(#shadow-inner)"
                    d="M 380 500 C 340 350, 380 150, 460 180 C 500 190, 540 190, 580 180 C 660 150, 700 350, 620 500 C 620 350, 620 280, 580 300 C 540 320, 500 320, 460 300 C 420 280, 380 350, 380 500 Z" 
                    stroke="#94a3b8" stroke-width="2" />
              <!-- Highlight for 3D Gloss -->
              <path fill="url(#grad-enamel-highlight)" filter="url(#enamel-blur)"
                    d="M 390 480 C 360 350, 395 180, 455 195 C 440 250, 400 400, 400 480 Z" />
              <path fill="url(#grad-enamel-highlight)" filter="url(#enamel-blur)"
                    d="M 610 480 C 640 350, 605 180, 545 195 C 560 250, 600 400, 600 480 Z" />
            </g>
            
            <!-- CEJ Line -->
            <path id="svg-cej" class="tooth-zone" fill="none" stroke="#64748b" stroke-width="4" stroke-dasharray="10,10" 
                  d="M 378 500 Q 500 550 622 500" />
            
            <!-- Pulp -->
            <g id="svg-pulpa" class="tooth-zone">
              <path fill="url(#grad-pulpa)" filter="url(#shadow-inner)"
                    d="M 430 550 C 430 400, 450 350, 470 380 C 500 410, 540 410, 570 380 C 590 350, 610 400, 610 550 C 610 650, 630 850, 620 1000 C 615 1020, 600 1020, 595 1000 C 580 850, 550 800, 520 800 C 490 800, 460 850, 445 1000 C 440 1020, 425 1020, 420 1000 C 410 850, 430 650, 430 550 Z" />
              
              <!-- Blood Vessels Details -->
              <path fill="none" stroke="#fca5a5" stroke-width="4" filter="url(#enamel-blur)"
                    d="M 470 420 C 470 500, 450 700, 430 1000 M 570 420 C 570 500, 590 700, 610 1000" />
              <path fill="none" stroke="#3b82f6" stroke-width="3" filter="url(#enamel-blur)"
                    d="M 480 430 C 480 500, 460 700, 440 1000 M 560 430 C 560 500, 580 700, 600 1000" />
            </g>

            <!-- ================= LABELS & LEADER LINES ================= -->"""

# Replace between <defs> and <!-- ================= LABELS & LEADER LINES ================= -->
import re
content = re.sub(r'<defs>.*<!-- ================= LABELS & LEADER LINES ================= -->', realistic_svg, content, flags=re.DOTALL)

# Adjust label dots coordinates because the tooth paths changed
labels_old = """            <g class="label-group" id="label-enamel" onclick="selectStructure('enamel')">
              <circle cx="580" cy="250" r="5" class="leader-dot" />
              <polyline points="580,250 670,200 780,200" class="leader-line" />
              <text x="790" y="195" class="leader-text">Email</text>
              <text x="790" y="215" class="leader-text-sub">(Enamel)</text>
            </g>

            <g class="label-group" id="label-dentin" onclick="selectStructure('dentin')">
              <circle cx="560" cy="350" r="5" class="leader-dot" />
              <polyline points="560,350 670,350 780,350" class="leader-line" />
              <text x="790" y="345" class="leader-text">Dentin</text>
            </g>

            <g class="label-group" id="label-pulpa" onclick="selectStructure('pulpa')">
              <circle cx="520" cy="450" r="5" class="leader-dot" />
              <polyline points="520,450 670,450 780,450" class="leader-line" />
              <text x="790" y="445" class="leader-text">Kamar Pulpa</text>
              <text x="790" y="465" class="leader-text-sub">(Pulp cavity)</text>
            </g>

            <g class="label-group" id="label-akar" onclick="selectStructure('akar')">
              <circle cx="505" cy="850" r="5" class="leader-dot" />
              <polyline points="505,850 670,850 780,850" class="leader-line" />
              <text x="790" y="845" class="leader-text">Saraf & Pembuluh</text>
              <text x="790" y="865" class="leader-text-sub">(Vessels & nerves)</text>
            </g>

            <g class="label-group" id="label-cementum" onclick="selectStructure('cementum')">
              <circle cx="580" cy="750" r="5" class="leader-dot" />
              <polyline points="580,750 670,750 780,750" class="leader-line" />
              <text x="790" y="755" class="leader-text">Sementum</text>
            </g>

            <g class="label-group" id="label-gingiva" onclick="selectStructure('gingiva')">
              <circle cx="300" cy="550" r="5" class="leader-dot" />
              <polyline points="300,550 200,480 90,480" class="leader-line" />
              <text x="80" y="475" class="leader-text" text-anchor="end">Gusi</text>
              <text x="80" y="495" class="leader-text-sub" text-anchor="end">(Gingiva)</text>
            </g>

            <g class="label-group" id="label-ligament" onclick="selectStructure('ligament')">
              <circle cx="410" cy="750" r="5" class="leader-dot" />
              <polyline points="410,750 280,750 160,750" class="leader-line" />
              <text x="150" y="745" class="leader-text" text-anchor="end">Ligamentum Periodontal</text>
              <text x="150" y="765" class="leader-text-sub" text-anchor="end">(Periodontal ligament)</text>
            </g>

            <g class="label-group" id="label-alveolar" onclick="selectStructure('alveolar')">
              <circle cx="300" cy="900" r="5" class="leader-dot" />
              <polyline points="300,900 240,900 130,900" class="leader-line" />
              <text x="120" y="895" class="leader-text" text-anchor="end">Tulang Alveolar</text>
              <text x="120" y="915" class="leader-text-sub" text-anchor="end">(Alveolar bone)</text>
            </g>"""

labels_new = """            <g class="label-group" id="label-enamel" onclick="selectStructure('enamel')">
              <circle cx="580" cy="250" r="5" class="leader-dot" />
              <polyline points="580,250 670,200 780,200" class="leader-line" />
              <text x="790" y="195" class="leader-text">Email</text>
              <text x="790" y="215" class="leader-text-sub">(Enamel)</text>
            </g>

            <g class="label-group" id="label-dentin" onclick="selectStructure('dentin')">
              <circle cx="550" cy="350" r="5" class="leader-dot" />
              <polyline points="550,350 670,350 780,350" class="leader-line" />
              <text x="790" y="345" class="leader-text">Dentin</text>
            </g>

            <g class="label-group" id="label-pulpa" onclick="selectStructure('pulpa')">
              <circle cx="520" cy="450" r="5" class="leader-dot" />
              <polyline points="520,450 670,450 780,450" class="leader-line" />
              <text x="790" y="445" class="leader-text">Kamar Pulpa</text>
              <text x="790" y="465" class="leader-text-sub">(Pulp cavity)</text>
            </g>

            <g class="label-group" id="label-akar" onclick="selectStructure('akar')">
              <circle cx="430" cy="850" r="5" class="leader-dot" />
              <polyline points="430,850 350,850 250,850" class="leader-line" />
              <text x="240" y="845" class="leader-text" text-anchor="end">Saraf & Pembuluh</text>
              <text x="240" y="865" class="leader-text-sub" text-anchor="end">(Vessels & nerves)</text>
            </g>

            <g class="label-group" id="label-cementum" onclick="selectStructure('cementum')">
              <circle cx="610" cy="750" r="5" class="leader-dot" />
              <polyline points="610,750 670,750 780,750" class="leader-line" />
              <text x="790" y="755" class="leader-text">Sementum</text>
            </g>

            <g class="label-group" id="label-gingiva" onclick="selectStructure('gingiva')">
              <circle cx="280" cy="550" r="5" class="leader-dot" />
              <polyline points="280,550 200,480 90,480" class="leader-line" />
              <text x="80" y="475" class="leader-text" text-anchor="end">Gusi</text>
              <text x="80" y="495" class="leader-text-sub" text-anchor="end">(Gingiva)</text>
            </g>

            <g class="label-group" id="label-ligament" onclick="selectStructure('ligament')">
              <circle cx="390" cy="750" r="5" class="leader-dot" />
              <polyline points="390,750 280,750 160,750" class="leader-line" />
              <text x="150" y="745" class="leader-text" text-anchor="end">Ligamentum Periodontal</text>
              <text x="150" y="765" class="leader-text-sub" text-anchor="end">(Periodontal ligament)</text>
            </g>

            <g class="label-group" id="label-alveolar" onclick="selectStructure('alveolar')">
              <circle cx="300" cy="950" r="5" class="leader-dot" />
              <polyline points="300,950 240,950 130,950" class="leader-line" />
              <text x="120" y="895" class="leader-text" text-anchor="end">Tulang Alveolar</text>
              <text x="120" y="915" class="leader-text-sub" text-anchor="end">(Alveolar bone)</text>
            </g>"""

content = content.replace(labels_old, labels_new)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated SVG paths and gradients to be highly realistic.")
