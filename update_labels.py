import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

css_addition = """
    /* SVG Labels (Leader Lines) */
    .label-group {
      cursor: pointer;
    }
    .leader-line {
      stroke: var(--text-sec);
      stroke-width: 1.5px;
      fill: none;
      transition: all 0.2s;
    }
    .leader-dot {
      fill: var(--text-sec);
      transition: all 0.2s;
    }
    .leader-text {
      fill: var(--text-main);
      font-size: 18px;
      font-weight: 500;
      transition: all 0.2s;
    }
    .leader-text-sub {
      fill: var(--text-sec);
      font-size: 14px;
      transition: all 0.2s;
    }
    .label-group:hover .leader-line {
      stroke: var(--accent);
      stroke-width: 2.5px;
    }
    .label-group:hover .leader-dot {
      fill: var(--accent);
      r: 6;
    }
    .label-group:hover .leader-text {
      fill: var(--accent);
      font-weight: 700;
    }
    .label-group.active .leader-line { stroke: var(--accent); stroke-width: 3px; }
    .label-group.active .leader-dot { fill: var(--accent); r: 6; }
    .label-group.active .leader-text { fill: var(--accent); font-weight: 700; }
"""

# Insert CSS before </style>
content = content.replace("  </style>", css_addition + "\n  </style>")

svg_labels = """
            <!-- ================= LABELS & LEADER LINES ================= -->
            
            <!-- Enamel -->
            <g class="label-group" id="label-enamel" onclick="selectStructure('enamel')">
              <circle cx="580" cy="250" r="4" class="leader-dot" />
              <polyline points="580,250 650,200 750,200" class="leader-line" />
              <text x="760" y="195" class="leader-text">Email</text>
              <text x="760" y="215" class="leader-text-sub">(Enamel)</text>
            </g>

            <!-- Dentin -->
            <g class="label-group" id="label-dentin" onclick="selectStructure('dentin')">
              <circle cx="560" cy="350" r="4" class="leader-dot" />
              <polyline points="560,350 650,350 750,350" class="leader-line" />
              <text x="760" y="355" class="leader-text">Dentin</text>
            </g>

            <!-- Pulp -->
            <g class="label-group" id="label-pulpa" onclick="selectStructure('pulpa')">
              <circle cx="520" cy="450" r="4" class="leader-dot" />
              <polyline points="520,450 650,450 750,450" class="leader-line" />
              <text x="760" y="445" class="leader-text">Kamar Pulpa</text>
              <text x="760" y="465" class="leader-text-sub">(Pulp cavity)</text>
            </g>

            <!-- Vessels & Nerves -->
            <g class="label-group" id="label-akar" onclick="selectStructure('akar')">
              <circle cx="505" cy="850" r="4" class="leader-dot" />
              <polyline points="505,850 650,850 750,850" class="leader-line" />
              <text x="760" y="845" class="leader-text">Saraf & Pembuluh Darah</text>
              <text x="760" y="865" class="leader-text-sub">(Vessels & nerves)</text>
            </g>

            <!-- Cementum -->
            <g class="label-group" id="label-cementum" onclick="selectStructure('cementum')">
              <circle cx="580" cy="750" r="4" class="leader-dot" />
              <polyline points="580,750 650,750 750,750" class="leader-line" />
              <text x="760" y="755" class="leader-text">Sementum</text>
            </g>

            <!-- Gingiva -->
            <g class="label-group" id="label-gingiva" onclick="selectStructure('gingiva')">
              <circle cx="300" cy="550" r="4" class="leader-dot" />
              <polyline points="300,550 220,500 120,500" class="leader-line" />
              <text x="110" y="495" class="leader-text" text-anchor="end">Gusi</text>
              <text x="110" y="515" class="leader-text-sub" text-anchor="end">(Gingiva)</text>
            </g>

            <!-- Periodontal Ligament -->
            <g class="label-group" id="label-ligament" onclick="selectStructure('ligament')">
              <circle cx="410" cy="750" r="4" class="leader-dot" />
              <polyline points="410,750 300,750 200,750" class="leader-line" />
              <text x="190" y="745" class="leader-text" text-anchor="end">Ligamentum Periodontal</text>
              <text x="190" y="765" class="leader-text-sub" text-anchor="end">(Periodontal ligament)</text>
            </g>

            <!-- Alveolar Bone -->
            <g class="label-group" id="label-alveolar" onclick="selectStructure('alveolar')">
              <circle cx="300" cy="900" r="4" class="leader-dot" />
              <polyline points="300,900 250,900 150,900" class="leader-line" />
              <text x="140" y="895" class="leader-text" text-anchor="end">Tulang Alveolar</text>
              <text x="140" y="915" class="leader-text-sub" text-anchor="end">(Alveolar bone)</text>
            </g>
"""

content = content.replace("</svg>", svg_labels + "\n          </svg>")

# Add script to handle active states for labels
js_addition = """
      // Update Label states
      document.querySelectorAll('.label-group').forEach(l => l.classList.remove('active'));
      const activeLabel = document.getElementById('label-' + id);
      if(activeLabel) activeLabel.classList.add('active');
"""
content = content.replace("if(svgEl) {", js_addition + "\n      if(svgEl) {")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Added SVG Labels")
